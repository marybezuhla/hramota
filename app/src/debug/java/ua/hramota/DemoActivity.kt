package ua.hramota

import android.app.Activity
import android.content.Intent
import android.net.Uri
import android.os.Bundle
import ua.hramota.data.Library
import ua.hramota.data.Note
import ua.hramota.data.Recents
import ua.hramota.data.Settings
import ua.hramota.data.Shelf
import ua.hramota.data.ShelfDef
import ua.hramota.doc.Format
import java.io.File
import java.util.Locale

/**
 * Debug build only. Replaces everything Hramota remembers with the invented demo documents
 * (assets/demo/<language>/, written by scripts/screenshots/make_demo.py), kept on the shelf the way
 * «Keep in Hramota» keeps them, with the book's cover; then opens the app.
 */
class DemoActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        val lang = if (Locale.getDefault().language == "uk") "uk" else "en"
        val worker = Thread { load(lang) }
        worker.start(); worker.join()
        startActivity(Intent(this, MainActivity::class.java).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TASK))
        finish()
    }

    private fun load(lang: String) {
        val library = Library.get(this)
        library.clearAll()
        Recents.get(this).clear()
        // The day and night themes of the store pictures, as in Tarilka: Beeswax and Spruce
        Settings.get(this).update { it.copy(theme = "system", dayScheme = "visk", nightScheme = "smereka") }
        val names = assets.open("demo/$lang/shelves.txt").bufferedReader().readLines().filter { it.isNotBlank() }
        val home = ShelfDef("demo-home", names[0], created = 1)
        val reading = ShelfDef("demo-reading", names[1], style = "wood", created = 2)
        library.putShelf(home); library.putShelf(reading)
        val src = File(filesDir, "demo-src").apply { deleteRecursively(); mkdirs() }
        val files = assets.list("demo/$lang").orEmpty().filter { !it.startsWith("cover-") && !it.endsWith(".txt") }
        val now = System.currentTimeMillis()
        files.sorted().forEachIndexed { i, name ->
            val f = File(src, name)
            assets.open("demo/$lang/$name").use { input -> f.outputStream().use { input.copyTo(it) } }
            val uri = Uri.fromFile(f)
            val id = Library.fingerprint(this, uri) ?: return@forEachIndexed
            val format = Format.detect(name, null)
            val book = format == Format.EPUB
            val shelves = when {
                book -> setOf(reading.id)
                format == Format.XLSX || (format == Format.DOCX && '(' !in name) -> setOf(home.id)
                else -> emptySet()
            }
            library.update(id) { ua.hramota.data.LibraryEntry(id, name, format.label, uri.toString(), openedAt = now - (i + 1) * 3_600_000L, shelves = shelves) }
            library.get(id)?.let { Shelf.keepCopy(this, it) }
            if (book) {
                // The book's own cover; the other documents get the covers Hramota draws for them
                assets.open("demo/$lang/cover-$name.png").use { Shelf.putCover(this, id, it.readBytes()) }
                // A few marked passages in paragraphs (block 0 is the first chapter's title), one with a note
                listOf(Note(3, 0, 3, 90, 0, at = 1), Note(5, 0, 5, 120, 1, if (lang == "uk") "Записати в зошит" else "Copy into the notebook", at = 2), Note(12, 0, 12, 80, 2, at = 3))
                    .forEach { library.putNote(id, it) }
            }
        }
    }
}

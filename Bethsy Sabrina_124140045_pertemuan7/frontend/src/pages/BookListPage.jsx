import { useEffect, useState } from "react";
import { Link } from "react-router-dom";
import { bookApi } from "../api/bookApi";
import BookList from "../components/book/BookList";

export default function BookListPage() {
  const [books, setBooks] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    bookApi.getAll().then(setBooks).catch((e) => setError(e.message));
  }, []);

  async function handleDelete(id) {
    if (!window.confirm("Hapus buku ini?")) return;
    try {
      await bookApi.delete(id);
      setBooks((list) => list.filter((b) => b.id !== id));
    } catch (e) {
      setError(e.message);
    }
  }

  return (
    <>
      <div className="mb-4 flex items-center justify-between">
        <h1 className="text-2xl font-bold">Daftar buku</h1>
        <Link className="btn" to="/books/new">Tambah buku</Link>
      </div>
      {error && <p role="alert" className="mb-3 text-red-700">{error}</p>}
      {books ? <BookList books={books} onDelete={handleDelete} /> : !error && <p>Memuat...</p>}
    </>
  );
}

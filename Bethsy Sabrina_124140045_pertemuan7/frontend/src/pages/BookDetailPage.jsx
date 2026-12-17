import { useEffect, useState } from "react";
import { Link, useParams } from "react-router-dom";
import { bookApi } from "../api/bookApi";

export default function BookDetailPage() {
  const { id } = useParams();
  const [book, setBook] = useState(null);
  const [error, setError] = useState("");

  useEffect(() => {
    bookApi.getById(id).then(setBook).catch((e) => setError(e.message));
  }, [id]);

  if (error) return <p role="alert" className="text-red-700">{error}</p>;
  if (!book) return <p>Memuat...</p>;

  return (
    <article className="space-y-2 rounded bg-white p-6 shadow">
      <h1 className="text-2xl font-bold">{book.title}</h1>
      <p>Penulis: {book.author}</p>
      <p>Kategori: {book.category.name}</p>
      <p>Harga: Rp{book.price.toLocaleString("id-ID")}</p>
      <div className="flex gap-4">
        <Link className="link" to={`/books/${id}/edit`}>Ubah</Link>
        <Link className="link" to="/books">Kembali</Link>
      </div>
    </article>
  );
}

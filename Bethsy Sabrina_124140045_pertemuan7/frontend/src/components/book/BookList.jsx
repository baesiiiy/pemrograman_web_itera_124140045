import BookItem from "./BookItem";

export default function BookList({ books, onDelete }) {
  if (books.length === 0) return <p>Belum ada buku.</p>;
  return (
    <ul className="divide-y divide-slate-200 rounded bg-white shadow">
      {books.map((b) => <BookItem key={b.id} book={b} onDelete={onDelete} />)}
    </ul>
  );
}

import { Link } from "react-router-dom";

export default function BookItem({ book, onDelete }) {
  return (
    <li className="flex flex-wrap justify-between gap-2 p-3">
      <span>
        <Link className="link" to={`/books/${book.id}`}>{book.title}</Link>, {book.author} ({book.category.name})
      </span>
      <span className="flex gap-3">
        <Link className="link" to={`/books/${book.id}/edit`}>Ubah</Link>
        <button className="danger" onClick={() => onDelete(book.id)}>Hapus</button>
      </span>
    </li>
  );
}

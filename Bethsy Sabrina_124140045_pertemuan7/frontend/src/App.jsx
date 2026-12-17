import { BrowserRouter, Link, Navigate, Route, Routes } from "react-router-dom";
import BookListPage from "./pages/BookListPage";
import BookDetailPage from "./pages/BookDetailPage";
import BookFormPage from "./pages/BookFormPage";
import CategoryPage from "./pages/CategoryPage";

export default function App() {
  return (
    <BrowserRouter>
      <div className="min-h-screen bg-slate-100">
        <header className="bg-white shadow">
          <nav className="mx-auto flex max-w-3xl gap-4 p-4">
            <Link className="link" to="/books">Buku</Link>
            <Link className="link" to="/categories">Kategori</Link>
          </nav>
        </header>
        <main className="mx-auto max-w-3xl p-4">
          <Routes>
            <Route path="/" element={<Navigate to="/books" replace />} />
            <Route path="/books" element={<BookListPage />} />
            <Route path="/books/new" element={<BookFormPage />} />
            <Route path="/books/:id" element={<BookDetailPage />} />
            <Route path="/books/:id/edit" element={<BookFormPage />} />
            <Route path="/categories" element={<CategoryPage />} />
          </Routes>
        </main>
      </div>
    </BrowserRouter>
  );
}

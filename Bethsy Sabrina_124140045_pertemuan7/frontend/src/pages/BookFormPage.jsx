import { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import { bookApi, categoryApi } from "../api/bookApi";

export default function BookFormPage() {
  const { id } = useParams();
  const navigate = useNavigate();
  const [form, setForm] = useState({ title: "", author: "", price: "", category_id: "" });
  const [categories, setCategories] = useState([]);
  const [error, setError] = useState("");
  const [busy, setBusy] = useState(Boolean(id));

  useEffect(() => {
    categoryApi.getAll().then(setCategories).catch((e) => setError(e.message));
    if (!id) return;
    bookApi.getById(id)
      .then(({ title, author, price, category_id }) => {
        setForm({ title, author, price, category_id });
        setBusy(false);
      })
      .catch((e) => setError(e.message));
  }, [id]);

  const bind = (name) => ({
    id: name,
    required: true,
    value: form[name],
    onChange: (e) => setForm({ ...form, [name]: e.target.value }),
  });

  async function handleSubmit(e) {
    e.preventDefault();
    setBusy(true);
    setError("");
    try {
      await (id ? bookApi.update(id, form) : bookApi.create(form));
      navigate("/books");
    } catch (err) {
      setError(err.message);
      setBusy(false);
    }
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-3 rounded bg-white p-6 shadow">
      <h1 className="text-2xl font-bold">{id ? "Ubah buku" : "Tambah buku"}</h1>
      {error && <p role="alert" className="text-red-700">{error}</p>}
      <label className="block" htmlFor="title">Judul<input {...bind("title")} maxLength={150} /></label>
      <label className="block" htmlFor="author">Penulis<input {...bind("author")} minLength={2} maxLength={100} /></label>
      <label className="block" htmlFor="price">Harga<input {...bind("price")} type="number" min="0.01" step="0.01" /></label>
      <label className="block" htmlFor="category_id">Kategori
        <select {...bind("category_id")}>
          <option value="">Pilih kategori</option>
          {categories.map((c) => <option key={c.id} value={c.id}>{c.name}</option>)}
        </select>
      </label>
      <button className="btn" disabled={busy}>Simpan</button>
    </form>
  );
}

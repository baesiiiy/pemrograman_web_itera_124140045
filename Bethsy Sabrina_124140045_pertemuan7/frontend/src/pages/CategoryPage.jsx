import { useEffect, useState } from "react";
import { categoryApi } from "../api/bookApi";

export default function CategoryPage() {
  const [categories, setCategories] = useState([]);
  const [name, setName] = useState("");
  const [editId, setEditId] = useState(null);
  const [error, setError] = useState("");

  async function run(action) {
    try {
      setError("");
      if (action) await action();
      setCategories(await categoryApi.getAll());
    } catch (e) {
      setError(e.message);
    }
  }
  useEffect(() => { run(); }, []);

  function handleSubmit(e) {
    e.preventDefault();
    run(async () => {
      await (editId ? categoryApi.update(editId, { name }) : categoryApi.create({ name }));
      setName("");
      setEditId(null);
    });
  }

  return (
    <>
      <h1 className="mb-4 text-2xl font-bold">Kategori</h1>
      {error && <p role="alert" className="mb-3 text-red-700">{error}</p>}
      <form onSubmit={handleSubmit} className="mb-4 flex gap-2">
        <input aria-label="Nama kategori" placeholder="Nama kategori" required minLength={2}
          value={name} onChange={(e) => setName(e.target.value)} />
        <button className="btn">{editId ? "Simpan" : "Tambah"}</button>
      </form>
      <ul className="divide-y divide-slate-200 rounded bg-white shadow">
        {categories.map((c) => (
          <li key={c.id} className="flex justify-between p-3">
            {c.name}
            <span className="flex gap-3">
              <button className="link" onClick={() => { setEditId(c.id); setName(c.name); }}>Ubah</button>
              <button className="danger" onClick={() => window.confirm("Hapus kategori ini?") && run(() => categoryApi.delete(c.id))}>Hapus</button>
            </span>
          </li>
        ))}
      </ul>
    </>
  );
}

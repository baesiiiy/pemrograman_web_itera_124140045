const API = "http://localhost:6543/api/v1";

async function request(path, method = "GET", body) {
  const res = await fetch(API + path, {
    method,
    headers: body && { "Content-Type": "application/json" },
    body: body && JSON.stringify(body),
  });
  if (res.status === 204) return null;
  const data = await res.json().catch(() => null);
  if (!res.ok) {
    throw new Error(data?.errors ? Object.values(data.errors).flat().join(", ") : `HTTP ${res.status}`);
  }
  return data;
}

const crud = (path) => ({
  getAll: () => request(path),
  getById: (id) => request(`${path}/${id}`),
  create: (data) => request(path, "POST", data),
  update: (id, data) => request(`${path}/${id}`, "PUT", data),
  delete: (id) => request(`${path}/${id}`, "DELETE"),
});

export const bookApi = crud("/books");
export const categoryApi = crud("/categories");

import { useState } from "react";

export default function AuthForm({ mode, onSubmit, loading }) {
  const [form, setForm] = useState({
    email: "",
    password: "",
    first_name: "",
    last_name: "",
    role: "USER",
  });

  function updateField(event) {
    setForm((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    onSubmit(form);
  }

  return (
    <form className="card form-card" onSubmit={handleSubmit}>
      <h1>{mode === "login" ? "Welcome back" : "Create account"}</h1>
      <p className="muted">Analyze job scams with ML, rules, and domain checks.</p>

      {mode === "register" && (
        <>
          <input name="first_name" placeholder="First name" value={form.first_name} onChange={updateField} />
          <input name="last_name" placeholder="Last name" value={form.last_name} onChange={updateField} />
        </>
      )}

      <input name="email" type="email" placeholder="Email" value={form.email} onChange={updateField} required />
      <input
        name="password"
        type="password"
        placeholder="Password"
        value={form.password}
        onChange={updateField}
        minLength={8}
        required
      />
      <button type="submit" disabled={loading}>
        {loading ? "Please wait..." : mode === "login" ? "Login" : "Register"}
      </button>
    </form>
  );
}

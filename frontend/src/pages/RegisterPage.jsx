import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import AuthForm from "../components/AuthForm";
import { api } from "../services/api";

export default function RegisterPage() {
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  async function handleRegister(form) {
    setLoading(true);
    setError("");
    try {
      await api.register(form);
      navigate("/login");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="auth-shell">
      <AuthForm mode="register" onSubmit={handleRegister} loading={loading} />
      {error ? <p className="error-text">{error}</p> : null}
      <p className="switch-link">
        Already registered? <Link to="/login">Login</Link>
      </p>
    </main>
  );
}

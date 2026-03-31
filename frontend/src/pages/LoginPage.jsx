import { useState } from "react";
import { Link, useNavigate } from "react-router-dom";
import AuthForm from "../components/AuthForm";
import { api } from "../services/api";

export default function LoginPage() {
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const navigate = useNavigate();

  async function handleLogin(form) {
    setLoading(true);
    setError("");
    try {
      const data = await api.login({ email: form.email, password: form.password });
      localStorage.setItem("accessToken", data.access);
      localStorage.setItem("refreshToken", data.refresh);
      localStorage.setItem("user", JSON.stringify(data.user));
      navigate("/");
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="auth-shell">
      <AuthForm mode="login" onSubmit={handleLogin} loading={loading} />
      {error ? <p className="error-text">{error}</p> : null}
      <p className="switch-link">
        New here? <Link to="/register">Create an account</Link>
      </p>
    </main>
  );
}

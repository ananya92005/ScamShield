import { useState } from "react";

const initialState = {
  company_name: "",
  email: "",
  url: "",
  job_description: "",
};

export default function AnalyzeForm({ onAnalyze, loading }) {
  const [form, setForm] = useState(initialState);

  function updateField(event) {
    setForm((current) => ({
      ...current,
      [event.target.name]: event.target.value,
    }));
  }

  function handleSubmit(event) {
    event.preventDefault();
    onAnalyze(form);
  }

  return (
    <form className="card form-card" onSubmit={handleSubmit}>
      <h2>Analyze Job Post</h2>
      <input name="company_name" placeholder="Company name" value={form.company_name} onChange={updateField} required />
      <input name="email" type="email" placeholder="Recruiter email" value={form.email} onChange={updateField} required />
      <input name="url" placeholder="Company website (optional)" value={form.url} onChange={updateField} />
      <textarea
        name="job_description"
        placeholder="Paste the full job description here..."
        value={form.job_description}
        onChange={updateField}
        minLength={20}
        rows={10}
        required
      />
      <button type="submit" disabled={loading}>
        {loading ? "Analyzing..." : "Check for Scam Risk"}
      </button>
    </form>
  );
}

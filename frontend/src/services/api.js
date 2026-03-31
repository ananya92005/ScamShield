import axios from "axios";

const API_BASE = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000/api/v1";

const client = axios.create({
  baseURL: API_BASE,
  headers: {
    "Content-Type": "application/json",
  },
});

client.interceptors.request.use((config) => {
  const token = localStorage.getItem("accessToken");
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});

function getErrorMessage(error) {
  const data = error?.response?.data;
  return (
    data?.details?.detail ||
    data?.details?.email?.[0] ||
    data?.details?.non_field_errors?.[0] ||
    data?.details?.job_description?.[0] ||
    error?.message ||
    "Request failed"
  );
}

async function request(config) {
  try {
    const response = await client.request(config);
    return response.data;
  } catch (error) {
    throw new Error(getErrorMessage(error));
  }
}

export const api = {
  login: (payload) =>
    request({
      url: "/auth/login/",
      method: "POST",
      data: payload,
    }),
  register: (payload) =>
    request({
      url: "/auth/register/",
      method: "POST",
      data: payload,
    }),
  me: () => request({ url: "/auth/me/" }),
  analyzeJob: (payload) =>
    request({
      url: "/analyze-job/",
      method: "POST",
      data: payload,
    }),
  getJobChecks: () => request({ url: "/job-checks/" }),
  createReport: (payload) =>
    request({
      url: "/reports/",
      method: "POST",
      data: payload,
    }),
};

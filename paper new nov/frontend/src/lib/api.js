import React from 'react';

export const ApiContext = React.createContext(null);

export function getCsrfToken() {
  if (typeof document !== 'undefined') {
    const meta = document.querySelector('meta[name="csrf-token"]');
    if (meta && meta.content) return meta.content;
  }
  if (typeof window !== 'undefined' && window.__STEP0_CSRF__) return String(window.__STEP0_CSRF__);
  return '';
}

export async function api(path, body, isForm = false) {
  const opts = { method: body !== undefined ? 'POST' : 'GET', headers: {} };
  const csrf = getCsrfToken();
  if (csrf) opts.headers['X-Step0-Token'] = csrf;
  if (body !== undefined) {
    if (isForm || (typeof FormData !== 'undefined' && body instanceof FormData)) {
      opts.body = body;
    } else {
      opts.headers['Content-Type'] = 'application/json';
      opts.body = JSON.stringify(body);
    }
  }
  const res = await fetch(path, opts);
  const text = await res.text();
  let data;
  try { data = text ? JSON.parse(text) : {}; } catch { data = { raw: text }; }
  if (!res.ok) {
    const err = new Error((data && (data.error || data.detail || data.message)) || ('HTTP ' + res.status));
    err.status = res.status;
    err.data = data;
    throw err;
  }
  return data;
}
api.get = (path) => api(path);
api.post = (path, body, isForm = false) => api(path, body, isForm);

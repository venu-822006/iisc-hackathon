const BASE_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000';

export async function analyzeResume(resume: File, jdText: string) {
  const form = new FormData();
  form.append('resume', resume);
  form.append('job_description', jdText);

  const res = await fetch(`${BASE_URL}/api/analyze/`, {
    method: 'POST',
    body: form,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Unknown error' }));
    throw new Error(err.detail ?? 'API request failed');
  }

  return res.json();
}

export async function getRoadmap(userId: string) {
  const res = await fetch(`${BASE_URL}/api/roadmap/${userId}`);
  if (!res.ok) throw new Error('Failed to fetch roadmap');
  return res.json();
}

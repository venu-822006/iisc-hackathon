import React, { useState } from 'react';
import FileUpload from '../components/FileUpload';
import { analyzeResume } from '../services/api';

const UploadPage: React.FC = () => {
  const [jd, setJd] = useState('');
  const [resumeFile, setResumeFile] = useState<File | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError]     = useState('');

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!resumeFile || !jd.trim()) return;
    setLoading(true);
    setError('');
    try {
      const result = await analyzeResume(resumeFile, jd);
      // Store result and navigate to dashboard
      sessionStorage.setItem('analysisResult', JSON.stringify(result));
      window.location.href = '/dashboard';
    } catch (err: any) {
      setError(err.message ?? 'Analysis failed');
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="upload-page">
      <h1>Upload Your Resume</h1>
      <form onSubmit={handleSubmit}>
        <FileUpload onFileSelected={setResumeFile} />
        <textarea
          placeholder="Paste the job description here…"
          value={jd}
          onChange={e => setJd(e.target.value)}
          rows={10}
        />
        {error && <p className="error">{error}</p>}
        <button type="submit" disabled={loading}>
          {loading ? 'Analysing…' : 'Analyse Skills'}
        </button>
      </form>
    </main>
  );
};

export default UploadPage;

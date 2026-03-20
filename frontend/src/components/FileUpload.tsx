import React, { useRef } from 'react';

interface Props { onFileSelected: (file: File) => void; }

const FileUpload: React.FC<Props> = ({ onFileSelected }) => {
  const inputRef = useRef<HTMLInputElement>(null);

  const handleChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    if (e.target.files?.[0]) onFileSelected(e.target.files[0]);
  };

  return (
    <div className="file-upload" onClick={() => inputRef.current?.click()}>
      <input ref={inputRef} type="file" accept=".pdf,.docx,.txt" style={{ display: 'none' }} onChange={handleChange} />
      <p>📎 Click to upload resume (.pdf / .docx / .txt)</p>
    </div>
  );
};

export default FileUpload;

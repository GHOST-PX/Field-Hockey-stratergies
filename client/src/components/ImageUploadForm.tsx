import React, { useState } from 'react';
import { uploadImageAndClassify } from '../services/api';

export default function ImageUploadForm(): React.ReactElement {
  const [file, setFile] = useState<File | null>(null);
  const [result, setResult] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!file) return;
    setLoading(true);
    try {
      const res = await uploadImageAndClassify(file);
      setResult(res.surface_type);
    } catch (err) {
      setResult('Error classifying image');
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="max-w-xl mx-auto p-4">
      <form onSubmit={onSubmit} className="space-y-4">
        <label className="block">
          <span className="text-gray-700">Upload court image</span>
          <input
            type="file"
            accept="image/*"
            onChange={(ev) => setFile(ev.target.files ? ev.target.files[0] : null)}
            className="mt-2"
          />
        </label>

        <div>
          <button
            type="submit"
            disabled={!file || loading}
            className="px-4 py-2 bg-blue-600 text-white rounded disabled:opacity-50"
          >
            {loading ? 'Classifying...' : 'Upload & Classify'}
          </button>
        </div>
      </form>

      {result && (
        <div className="mt-6 p-4 bg-white shadow rounded">
          <h3 className="text-lg font-semibold">Surface classification</h3>
          <p className="mt-2 text-xl">{result}</p>
        </div>
      )}
    </div>
  );
}

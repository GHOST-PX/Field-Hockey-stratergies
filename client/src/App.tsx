import React from 'react';
import './App.css';
import ImageUploadForm from './components/ImageUploadForm';
import StrategyDisplay from './components/StrategyDisplay';

function App(): React.ReactElement {
  return (
    <div className="min-h-screen bg-gray-100">
      <div className="container mx-auto py-8">
        <h1 className="text-2xl font-bold mb-4 text-center">Field Hockey Predictive Strategies</h1>
        <ImageUploadForm />
        <div className="mt-8">
          <StrategyDisplay />
        </div>
      </div>
    </div>
  );
}

export default App;

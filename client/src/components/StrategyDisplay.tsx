import React, { useEffect, useState } from 'react';
import { getPrediction, StrategyData } from '../services/api';

export default function StrategyDisplay(): React.ReactElement {
  const [data, setData] = useState<StrategyData | null>(null);
  const [loading, setLoading] = useState(false);

  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    let mounted = true;
    setLoading(true);
    getPrediction()
      .then((d) => mounted && setData(d))
      .catch((err: Error) => mounted && setError(err.message))
      .finally(() => mounted && setLoading(false));
    return () => {
      mounted = false;
    };
  }, []);

  if (loading) return <div className="p-4">Loading prediction...</div>;
  if (error)
    return (
      <div className="p-4 max-w-3xl mx-auto">
        <div className="p-4 bg-red-50 border border-red-200 text-red-800 rounded">
          <strong>Prediction Unavailable:</strong> Cannot reach backend
        </div>
      </div>
    );
  if (!data) return <div className="p-4">No prediction available</div>;

  return (
    <div className="max-w-3xl mx-auto p-4 grid grid-cols-1 md:grid-cols-3 gap-4">
      <div className="p-4 bg-white rounded shadow text-center">
        <div className="text-3xl">⚽</div>
        <h4 className="font-bold mt-2">Formation</h4>
        <p className="text-xl mt-1">{data.optimal_formation}</p>
      </div>

      <div className="p-4 bg-white rounded shadow text-center">
        <div className="text-3xl">💨</div>
        <h4 className="font-bold mt-2">Ball Speed</h4>
        <p className="text-xl mt-1">{data.ball_speed_modifier}</p>
      </div>

      <div className="p-4 bg-white rounded shadow text-center">
        <div className="text-3xl">🧭</div>
        <h4 className="font-bold mt-2">Recommendation</h4>
        <p className="text-lg mt-1">{data.strategy_recommendation}</p>
      </div>
    </div>
  );
}

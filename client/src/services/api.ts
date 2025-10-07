export interface StrategyData {
  optimal_formation: string;
  ball_speed_modifier: number;
  strategy_recommendation: string;
}

export async function getPrediction(): Promise<StrategyData> {
  const res = await fetch('/api/v1/predict/strategy', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({}),
  });
  if (!res.ok) {
    throw new Error(`Prediction request failed: ${res.status}`);
  }
  const body = await res.json();
  if (body.status !== 'ok') throw new Error(body.message || 'prediction error');
  return body.strategy as StrategyData;
}

export async function uploadImageAndClassify(file: File): Promise<{ surface_type: string }> {
  const form = new FormData();
  // backend expects the file param name to be 'image'
  form.append('image', file);

  const res = await fetch('/api/v1/surface/classify', {
    method: 'POST',
    body: form,
  });
  if (!res.ok) throw new Error(`Upload failed: ${res.status}`);
  return res.json();
}

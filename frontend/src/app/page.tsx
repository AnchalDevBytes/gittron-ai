"use client";
import { useEffect, useState } from "react";

type HealthResponse = {
  status: string;
  service: string;
};

export default function Home() {
  const [health, setHealth] = useState<HealthResponse | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const checkBackend = async () => {
      try {
        const response = await fetch(
          `${process.env.NEXT_PUBLIC_API_BASE_URL}/api/v1/health`,
        );

        if (!response.ok) {
          throw new Error("Backend request failed");
        }

        const data: HealthResponse = await response.json();
        setHealth(data);
      } catch {
        setError("Unable to connect to Gittron backend");
      }
    };

    checkBackend();
  }, []);

  return (
    <main className="flex min-h-screen flex-col items-center justify-center gap-4">
      <h1 className="text-3xl font-bold">Gittron AI</h1>

      <p>AI-powered GitHub Code Review Platform</p>

      {health && (
        <p className="text-green-600">Backend Connected: {health.status}</p>
      )}

      {error && <p className="text-red-600">{error}</p>}
    </main>
  );
}

import { NextResponse } from 'next/server';

export async function POST(req: Request) {
  try {
    const { session_id, message } = await req.json();

    // Proxy request securely to FastAPI backend
    const backendRes = await fetch("http://127.0.0.1:8000/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id, message }),
    });

    if (!backendRes.ok) {
      return NextResponse.json({ error: "Backend error" }, { status: backendRes.status });
    }

    const data = await backendRes.json();
    return NextResponse.json(data);
  } catch (error) {
    console.error("Proxy error:", error);
    return NextResponse.json({ error: "Internal Server Error" }, { status: 500 });
  }
}

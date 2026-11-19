export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';

export async function GET() {
  return NextResponse.json({
    status: 'healthy',
    timestamp: new Date().toISOString(),
    service: 'forge-webapp',
    version: '1.0.0',
    errors: [],
    lastObservation: new Date().toISOString()
  });
}
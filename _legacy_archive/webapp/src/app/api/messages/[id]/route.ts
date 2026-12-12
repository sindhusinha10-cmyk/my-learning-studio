export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { promises as fs } from 'fs';
import path from 'path';

export async function GET(
  request: Request,
  { params }: { params: Promise<{ id: string }> }
) {
  const { id } = await params;
  
  const mailDir = path.join(process.cwd(), '..', 'work', 'coordination-v1', 'data', 'mail', 'kilo');
  
  try {
    const filePath = path.join(mailDir, `${id}.json`);
    const content = await fs.readFile(filePath, 'utf-8');
    const data = JSON.parse(content);
    
    return NextResponse.json(data);
  } catch (error) {
    return NextResponse.json(
      { error: 'Message not found', id },
      { status: 404 }
    );
  }
}
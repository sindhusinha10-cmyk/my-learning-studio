export const dynamic = 'force-dynamic';
import { NextResponse } from 'next/server';
import { promises as fs } from 'fs';
import path from 'path';

interface Story {
  id: string;
  title: string;
  state: string;
  assignee: string | null;
  description?: string;
}

interface MailMessage {
  id: string;
  time: string;
  sender: string;
  to: string;
  subject: string;
  body: string;
  ack: any;
}

async function readStories(): Promise<Story[]> {
  const storyDir = path.join(process.cwd(), '..', 'work', 'coordination-v1', 'data', 'stories');
  const stories: Story[] = [];
  
  try {
    const files = await fs.readdir(storyDir);
    for (const file of files) {
      if (file.endsWith('.json')) {
        const content = await fs.readFile(path.join(storyDir, file), 'utf-8');
        const data = JSON.parse(content);
        stories.push({
          id: data.id,
          title: data.title,
          state: data.state,
          assignee: data.assignee,
          description: data.description
        });
      }
    }
  } catch (error) {
    console.error('Error reading stories:', error);
  }
  
  return stories;
}

async function readMailSummaries(): Promise<any[]> {
  const mailDir = path.join(process.cwd(), '..', 'work', 'coordination-v1', 'data', 'mail', 'kilo');
  const messages = [];
  
  try {
    const files = await fs.readdir(mailDir);
    for (const file of files.slice(-10)) {
      if (file.endsWith('.json')) {
        const content = await fs.readFile(path.join(mailDir, file), 'utf-8');
        const data = JSON.parse(content);
        messages.push({
          id: data.id,
          time: data.time,
          sender: data.sender,
          subject: data.subject,
          ack: data.ack ? { id: data.ack.id, time: data.ack.time } : null
        });
      }
    }
  } catch (error) {
    console.error('Error reading mail:', error);
  }
  
  return messages.reverse();
}

export async function GET() {
  const [stories, mailSummaries] = await Promise.all([
    readStories(),
    readMailSummaries()
  ]);
  
  return NextResponse.json({
    timestamp: new Date().toISOString(),
    stories,
    mailSummaries,
    roster: [
      { id: 'kilo', name: 'Kilo', role: 'Lead Technical Specialist', session: 'kilo-legion' },
      { id: 'auditor3', name: 'Auditor 3', role: 'Independent Compliance Auditor', session: 'arena/74dbb66f-mp' },
      { id: 'researcher2', name: 'Researcher 2', role: 'Curriculum/Teaching Lead', session: 'arena/0bc8aeb1-mp' },
      { id: 'chief', name: 'Chief', role: 'Factory Coordinator', session: 'chief-main' }
    ],
    migrationPhase: 'H17_REPAIRS_IN_PROGRESS',
    provenance: {
      branch: 'arena/deepai-master-factory',
      commit: '78e26082',
      fetchedAt: new Date().toISOString()
    }
  });
}
// webapp/src/lib/polityApi.ts
// Direct client-side and server-side integration bridge between Next.js and the FastAPI Polity server (port 8095).

export interface BackendStats {
  chapters: number;
  subtopics: number;
  pdfs_count: number;
  research_docs_count: number;
  canonical_books_count: number;
  status: string;
}

export interface PipelinePhase {
  id: string;
  num: string;
  name: string;
  tag: string;
  desc: string;
  deliverables: string[];
  status: string;
  badge_class: string;
  color: string;
  icon: string;
  group: string;
  responsible: string;
}

export interface PipelineResponse {
  total_phases: number;
  phases: PipelinePhase[];
  current_affairs_count: number;
}

export interface FreeModel {
  id: string;
  name: string;
  provider: string;
  status: string;
  specialty: string;
  latency: string;
  free_tier_limits: string;
}

export interface FreeModelsResponse {
  total_free_models: number;
  models: FreeModel[];
  note: string;
}

const BACKEND_BASE = typeof window === 'undefined' 
  ? 'http://127.0.0.1:8095' 
  : '/api/polity';

export async function fetchBackendStats(): Promise<BackendStats | null> {
  try {
    const res = await fetch(`${BACKEND_BASE}/stats`, { cache: 'no-store' });
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.error('Error fetching backend stats:', err);
    return null;
  }
}

export async function fetchPipelinePhases(): Promise<PipelineResponse | null> {
  try {
    const res = await fetch(`${BACKEND_BASE}/pipeline`, { cache: 'no-store' });
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.error('Error fetching pipeline phases:', err);
    return null;
  }
}

export async function fetchFreeModels(): Promise<FreeModelsResponse | null> {
  try {
    const res = await fetch(`${BACKEND_BASE}/free-models`, { cache: 'no-store' });
    if (!res.ok) return null;
    return await res.json();
  } catch (err) {
    console.error('Error fetching free models:', err);
    return null;
  }
}

export async function searchPolityKnowledge(query: string): Promise<any> {
  try {
    const res = await fetch(`${BACKEND_BASE}/search?q=${encodeURIComponent(query)}`);
    if (!res.ok) return { results: [] };
    return await res.json();
  } catch (err) {
    console.error('Error searching polity knowledge:', err);
    return { results: [] };
  }
}

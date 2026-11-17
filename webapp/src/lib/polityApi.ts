// webapp/src/lib/polityApi.ts
// Direct client-side and server-side integration bridge between Next.js and the FastAPI Polity server (port 8095).
// Multi-provider API routing with automatic fallback to free-tier models.
// Zero-Dash Invariant: 0 em-dashes, 0 en-dashes across all code and copy.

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

// ---------------------------------------------------------------------------
// MULTI-PROVIDER API KEY CONFIGURATION
// Keys are read from environment variables (never hardcoded).
// Providers are tried in order: kilo (free) → openrouter (free tier) → openai (paid fallback).
// ---------------------------------------------------------------------------

const KILO_API_KEY = process.env.KILO_API_KEY || '';
const OPENROUTER_API_KEY = process.env.OPENROUTER_API_KEY || '';
const OPENAI_API_KEY = process.env.OPENAI_API_KEY || '';

const BACKEND_BASE = typeof window === 'undefined'
  ? 'http://127.0.0.1:8095'
  : '/api/polity';

interface ModelProvider {
  id: string;
  name: string;
  provider: string;      // 'kilo' | 'openrouter' | 'openai'
  baseUrl: string;
  apiKey: string;
  isFree: boolean;
  costTier: 'free' | 'paid';
}

// Model routing configuration: query type → ordered list of model providers
// Each entry: [primary, fallback1, fallback2, ...]
const MODEL_ROUTING: Record<string, string[]> = {
  'factual-lookup': ['kilo-auto/free', 'google/gemini-1.5-flash-8b:free', 'openai/gpt-4o-mini'],
  'deep-research': ['nvidia/nemotron-3-ultra', 'openrouter/anthropic/claude-3-5-sonnet-20241022', 'openrouter/meta-llama/llama-3.3-70b-instruct:free'],
  'content-writing': ['kilo-auto/free', 'openrouter/anthropic/claude-3-5-sonnet-20241022', 'openrouter/meta-llama/llama-3.3-70b-instruct:free'],
  'code-generation': ['openrouter/meta-llama/llama-3.3-70b-instruct:free', 'kilo-auto/free', 'openrouter/anthropic/claude-3-5-sonnet-20241022'],
  'current-affairs': ['google/gemini-2.0-flash-exp:free', 'openrouter/google/gemini-1.5-flash-8b:free', 'kilo-auto/free'],
  'bulk-fact-check': ['google/gemini-1.5-flash-8b:free', 'openrouter/meta-llama/llama-3.3-70b-instruct:free', 'kilo-auto/free'],
  'source-conflict-resolution': ['nvidia/nemotron-3-ultra', 'openrouter/anthropic/claude-3-5-sonnet-20241022', 'openrouter/meta-llama/llama-3.3-70b-instruct:free'],
};

const PROVIDER_CONFIGS: Record<string, ModelProvider> = {
  kilo: {
    id: 'kilo-auto/free',
    name: 'Kilo Auto Free',
    provider: 'kilo',
    baseUrl: 'https://kilo-api.sovran.ai/v1',
    apiKey: process.env.KILO_API_KEY || '',
    isFree: true,
    costTier: 'free',
  },
  openrouter: {
    id: 'openrouter',
    name: 'OpenRouter',
    provider: 'openrouter',
    baseUrl: 'https://openrouter.ai/api/v1',
    apiKey: process.env.OPENROUTER_API_KEY || '',
    isFree: true,
    costTier: 'free',
  },
  openai: {
    id: 'openai',
    name: 'OpenAI',
    provider: 'openai',
    baseUrl: 'https://api.openai.com/v1',
    apiKey: process.env.OPENAI_API_KEY || '',
    isFree: false,
    costTier: 'paid',
  },
};

/**
 * Resolve the best available model for a given query type using the routing table.
 * Falls back through the ordered list until a model with an available API key is found.
 */
export function getModelForQuery(queryType: string): { provider: string; modelId: string; apiKey: string; baseUrl: string } | null {
  const order = MODEL_ROUTING[queryType];
  if (!order) {
    console.warn(`[queryRouter] No routing config for query type: ${queryType}`);
    return null;
  }

  for (const modelId of order) {
    const providerInfo = PROVIDER_CONFIGS[modelId.split('/')[0] || modelId];
    if (!providerInfo) continue;
    if (!providerInfo.apiKey) continue; // skip if no API key configured

    return {
      provider: providerInfo.provider,
      model: modelId,
      apiKey: providerInfo.apiKey,
      baseUrl: providerInfo.baseUrl,
    };
  }

  return null;
}

/**
 * Run a query through the multi-provider fallback router.
 * Tries each model in order until one succeeds.
 */
export async function queryWithFallback(
  queryType: 'factual-lookup' | 'deep-research' | 'content-writing' | 'code-generation' | 'current-affairs' | 'bulk-fact-check' | 'source-conflict-resolution',
  prompt: string,
  options?: { temperature?: number; max_tokens?: number }
): Promise<{ text: string; model: string; provider: string; attempts: number }> {
  const order = MODEL_ROUTING[queryType];
  if (!order) {
    throw new Error(`No routing config for query type: ${queryType}`);
  }

  const errors: string[] = [];

  for (const modelId of order) {
    const providerInfo = PROVIDER_CONFIGS[modelId.split('/')[0] || modelId];
    if (!providerInfo || !providerInfo.apiKey) {
      continue; // skip if no API key configured
    }

    try {
      const response = await fetch(`${providerInfo.baseUrl}/chat/completions`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'Authorization': `Bearer ${providerInfo.apiKey}`,
        },
        body: JSON.stringify({
          model: modelId,
          messages: [{ role: 'user', content: prompt }],
          temperature: options?.temperature ?? 0.7,
          max_tokens: options?.max_tokens ?? 1000,
        }),
      });

      if (!res.ok) {
        const errorText = await res.text();
        throw new Error(`${providerInfo.name} ${res.status}: ${errorText}`);
      }

      const data = await res.json();
      return {
        text: data.choices?.[0]?.message?.content || '',
        model: modelId,
        provider: providerInfo.provider,
        attempts: 1, // will be incremented below if we loop
      };
    } catch (err) {
      errors.push(`${providerInfo.name}: ${err.message}`);
      continue;
    }
  }

  throw new Error(`All model providers failed for query type "${queryType}":\n${errors.join('\n')}`);
}

/**
 * High-level helper: get a factual answer using the best available free model.
 */
export async function answerFactualQuestion(query: string): Promise<string> {
  const result = await queryWithFallback('factual-lookup', query, {
    temperature: 0.3,
    max_tokens: 500,
  });
  return result.text;
}

export async function answerDeepResearchQuestion(query: string): Promise<string> {
  const result = await queryWithFallback('deep-research', query, {
    temperature: 0.5,
    max_tokens: 1500,
  });
  return result.text;
}

export { queryWithFallback, answerFactualQuestion, answerDeepResearchQuestion };
export type { FactCheckResult, FactCheckResultItem, FactCheckSummary };
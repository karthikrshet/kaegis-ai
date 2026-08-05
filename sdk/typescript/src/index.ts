export interface AegisConfig {
  apiKey: string;
  baseUrl?: string;
  organizationId?: string;
  workspaceId?: string;
}

export class AegisClient {
  private apiKey: string;
  private baseUrl: string;
  private orgId: string;
  private wsId: string;

  constructor(config: AegisConfig) {
    this.apiKey = config.apiKey;
    this.baseUrl = config.baseUrl || 'http://localhost:8000/api/v1';
    this.orgId = config.organizationId || 'default-org';
    this.wsId = config.workspaceId || 'default-workspace';
  }

  async chatCompletion(prompt: string, model: string = 'gpt-4o', provider: str = 'openai') {
    const response = await fetch(`${this.baseUrl}/llm/chat/completions`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-API-Key': this.apiKey,
        'X-Organization-ID': this.orgId,
        'X-Workspace-ID': this.wsId,
      },
      body: JSON.stringify({
        provider,
        model,
        messages: [{ role: 'user', content: prompt }],
      }),
    });
    return await response.json();
  }

  async queryRag(query: string, collectionName: string = 'default_kb') {
    const response = await fetch(`${this.baseUrl}/rag/query`, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-API-Key': this.apiKey,
        'X-Organization-ID': this.orgId,
        'X-Workspace-ID': this.wsId,
      },
      body: JSON.stringify({ query, collection_name: collectionName }),
    });
    return await response.json();
  }
}

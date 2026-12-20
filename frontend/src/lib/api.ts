import { supabase } from "@/lib/supabase";
export async function api<T>(path: string, init: RequestInit = {}): Promise<T> {
  const { data } = await supabase.auth.getSession();
  const response = await fetch(`${process.env.NEXT_PUBLIC_API_URL}${path}`, { ...init, headers: { ...(init.body instanceof FormData ? {} : { "Content-Type": "application/json" }), ...init.headers, Authorization: `Bearer ${data.session?.access_token ?? ""}` } });
  if (!response.ok) { const error = await response.json().catch(() => ({})); throw new Error(error.detail ?? "Request failed"); }
  if (response.status === 204) return undefined as T;
  return response.json() as Promise<T>;
}

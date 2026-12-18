import { GraphQLClient } from 'graphql-request';
import { getWpConfig } from '../wp/config';

export const WP_GRAPHQL_URL =
	import.meta.env.PUBLIC_WP_GRAPHQL_URL ||
	import.meta.env.WP_GRAPHQL_URL ||
	'http://parking-system.local/graphql';

export const WP_BASE_URL =
	import.meta.env.PUBLIC_WP_BASE_URL ||
	import.meta.env.WP_BASE_URL ||
	'http://parking-system.local';

export async function wpGraphQL<TData = Record<string, unknown>>(
	query: string,
	variables?: Record<string, unknown>
): Promise<TData> {
	const { graphqlUrl } = getWpConfig();
	const client = new GraphQLClient(graphqlUrl || WP_GRAPHQL_URL, {
		headers: {
			'Content-Type': 'application/json',
		},
	});
	return client.request<TData>(query, variables);
}

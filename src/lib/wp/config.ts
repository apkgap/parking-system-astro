export interface HeadlessWpConfig {
	wpBaseUrl: string;
	graphqlUrl: string;
	ajaxUrl: string;
	restUrl: string;
	customRestUrl: string;
	carrentRestUrl: string;
	homeUrl: string;
	checkoutUrl: string;
	lang: 'th' | 'en';
	nonces: Record<string, string>;
	user: {
		isLoggedIn: boolean;
		id: number;
		displayName?: string;
		email?: string;
		phone?: string;
		lineId?: string;
	};
}

declare global {
	interface Window {
		fluffyReactConfig?: Partial<HeadlessWpConfig>;
		__OKP_CONFIG__?: Partial<HeadlessWpConfig>;
	}
}

function trimTrailingSlash(url: string): string {
	return url.replace(/\/+$/, '');
}

export function getWpBaseUrl(): string {
	const envBase =
		(typeof import.meta !== 'undefined' && import.meta.env?.PUBLIC_WP_BASE_URL) ||
		(typeof import.meta !== 'undefined' && import.meta.env?.WP_BASE_URL) ||
		'http://parking-system.local';
	return trimTrailingSlash(String(envBase));
}

export function getWpConfig(): HeadlessWpConfig {
	const wpBaseUrl = getWpBaseUrl();
	const runtimeOverride =
		typeof window !== 'undefined'
			? window.__OKP_CONFIG__ || window.fluffyReactConfig || {}
			: {};

	const graphqlUrl =
		runtimeOverride.graphqlUrl ||
		(typeof import.meta !== 'undefined' && import.meta.env?.PUBLIC_WP_GRAPHQL_URL) ||
		(typeof import.meta !== 'undefined' && import.meta.env?.WP_GRAPHQL_URL) ||
		`${wpBaseUrl}/graphql`;

	return {
		wpBaseUrl,
		graphqlUrl: String(graphqlUrl),
		ajaxUrl: runtimeOverride.ajaxUrl || `${wpBaseUrl}/wp-admin/admin-ajax.php`,
		restUrl: runtimeOverride.restUrl || `${wpBaseUrl}/wp-json/`,
		customRestUrl: runtimeOverride.customRestUrl || `${wpBaseUrl}/wp-json/custom/v1/`,
		carrentRestUrl: runtimeOverride.carrentRestUrl || `${wpBaseUrl}/wp-json/carrent/`,
		homeUrl: runtimeOverride.homeUrl || '/',
		checkoutUrl: runtimeOverride.checkoutUrl || `${wpBaseUrl}/checkout/`,
		lang: runtimeOverride.lang === 'en' ? 'en' : 'th',
		nonces: runtimeOverride.nonces || {},
		user: runtimeOverride.user || { isLoggedIn: false, id: 0 },
	};
}

export function setWpConfig(overrides: Partial<HeadlessWpConfig>): void {
	if (typeof window === 'undefined') {
		return;
	}
	window.__OKP_CONFIG__ = {
		...(window.__OKP_CONFIG__ || {}),
		...overrides,
	};
}

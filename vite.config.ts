import fs from "node:fs";
import path from "node:path";
import toml from "toml";
import { defineConfig } from "vite";

const root_dir = path.resolve(__dirname);
const src_dir = `${root_dir}/src`;
const static_dir = `${root_dir}/static`;
const configPath = `${root_dir}/config.toml`;

function getConfig() {
	try {
		return toml.parse(fs.readFileSync(configPath, "utf-8"));
	} catch (error) {
		const err = error as Error;

		if (err.message.includes("no such file")) {
			console.error(
				`[ERROR] Config file not found at: ${root_dir}/config.toml`,
			);
			process.exit(1);
		} else {
			console.error(`[ERROR] Failed to parse config file: ${err.message}`);
			process.exit(1);
		}
	}
}

const config = getConfig();
const viteConfig = config.vite || {};
const hmrDomain = viteConfig.domain || "localhost";
const vitePort = viteConfig.port || 5173;
const viteHost = viteConfig.host || "0.0.0.0";

export default defineConfig({
	root: src_dir,
	build: {
		manifest: true,
		outDir: `${static_dir}/client`,
		emptyOutDir: true,
		rollupOptions: {
			input: `${src_dir}/client/main.ts`,
		},
	},
	server: {
		host: viteHost,
		port: vitePort,
		strictPort: true,
		cors: {
			origin: "*",
			methods: "*",
		},
		hmr: {
			host: hmrDomain,
		},
	},
});

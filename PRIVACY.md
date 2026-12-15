# Privacy Policy — SinoGate Dify Plugin

## Data Sent by This Plugin

When you invoke a model through this plugin in Dify, the plugin sends your prompt messages, conversation history, tool definitions, and model parameters over HTTPS to the selected official SinoGate gateway endpoint:

- Global: `https://api.sinogate.ai/v1`
- China Mainland: `https://api.shenkongdu.com/v1`

No other third-party hosts or analytics services are contacted by this plugin.

## Credentials

Your SinoGate API key is stored and managed exclusively by Dify's encrypted credential storage. The plugin reads the key in memory only to authorize HTTPS requests to the SinoGate API and redacts the key from error messages.

## Data Retention

This plugin does not persist prompts, completions, or credentials on disk. For SinoGate's platform-level privacy policy, see:

- https://sinogate.ai/docs/legal/privacy
- https://shenkongdu.com/docs/legal/privacy

## Contact

For privacy inquiries, contact `support@sinogate.ai`.

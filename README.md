# SinoGate Model Provider Plugin for Dify

Official **SinoGate / 深空渡** Model Provider plugin for [Dify](https://dify.ai), giving Dify Chatflows, Workflows, and Agents unified access to China's frontier LLMs (`DeepSeek-V4.1-Flash`, `DeepSeek-V4-Pro`, `Qwen4-Max`, `GLM-5.4`, `Kimi-K3.1-Pro`, `MiniMax-M3`, plus any custom model ID from the live catalog) with one API key.

## Features

- **Predefined frontier models**: `deepseek-v4-1-flash-261017`, `deepseek-v4-pro-ga-260813`, `qwen4-max`, `glm-5.4`, `kimi-k3.1-pro`, `MiniMax-M3`
- **Custom model IDs**: Add any model listed at `https://sinogate.ai/models` (or `https://shenkongdu.com/models`) via Dify's customizable model form
- **Reasoning & Tool Calling**: Supports streaming reasoning traces (`<think>`), vision input, multi-tool calls, and structured JSON output
- **Two official HTTPS endpoints**: Global (`https://api.sinogate.ai/v1`) and China Mainland (`https://api.shenkongdu.com/v1`)

## Setup

1. Install the **SinoGate** plugin from the Dify Marketplace (or upload the `.difypkg` file).
2. Create an API key (`sk-sg-...`):
   - Global (USD): https://sinogate.ai/app/keys
   - China Mainland (CNY): https://shenkongdu.com/app/keys
3. In Dify, go to **Settings → Model Providers → SinoGate**:
   - Paste your **API Key** (`sk-sg-...`).
   - Choose your **Gateway Endpoint** (`Global` or `China Mainland`).
   - Click **Save** (validates credentials against `/v1/chat/completions`).
4. Select any SinoGate model in your Dify Chatflow, Workflow, or Agent node.

## Connection & Requirements

- Requires outbound HTTPS access to `api.sinogate.ai` (Global) or `api.shenkongdu.com` (China Mainland).
- No local GPU or extra binaries required.

## Source Repository & Documentation

- Source code: https://github.com/sinogate-hq/dify-plugin-sinogate
- Documentation: https://sinogate.ai/docs/use-cases/dify
- Privacy policy: [PRIVACY.md](./PRIVACY.md)

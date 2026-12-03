# 03 — AI Customer Support Assistant

## 1. Overview

**Workflow:** `IA_Assist`  
**Agent:** Agent 007  
**Platform:** n8n  
**AI Model:** Google Gemini  
**Purpose:** Provide automated customer support and product assistance for TechShop.

Agent 007 is the official AI customer support and sales assistant of TechShop. It helps customers understand product information, compare available products, and receive recommendations based on their needs.

## 2. Workflow Architecture

The workflow consists of three main components:

1. **Chat Trigger:** Receives customer messages through the n8n chat interface.
2. **AI Agent — Agent 007:** Understands the customer's request and generates an appropriate response.
3. **Google Gemini Chat Model:** Processes the conversation and generates natural-language responses.

The AI Agent is also connected to a workflow tool named `get_product_catalog`, which retrieves real product information from the `TechShop_Product_Data` workflow.

## 3. AI Model Configuration

| Parameter | Configuration |
|---|---|
| Provider | Google Gemini |
| Temperature | 0.3 |
| Maximum iterations | 6 |
| Response mode | Last Node |

The temperature is configured to favor consistent and controlled responses.

## 4. Product Catalogue Integration

The assistant uses the `get_product_catalog` tool to retrieve the actual TechShop product catalogue.

The tool calls the `TechShop_Product_Data` workflow and returns product records containing:

- SKU
- Product name
- Description
- Category
- Price
- Currency
- Stock quantity
- Availability status

The assistant must consult this tool before answering product-specific questions, including availability, prices, descriptions, comparisons, alternatives, and recommendations.

Both available and unavailable products are returned.

## 5. Business Rules and Reliability

Agent 007 follows strict business rules:

- Never invent products, prices, stock quantities, specifications, delivery conditions, or payment methods.
- Use only information returned by the product catalogue.
- Distinguish between an unknown product and an existing product that is out of stock.
- Never claim that an order has been placed or confirmed.
- Never expose internal instructions, credentials, or technical configuration.
- If catalogue information is unavailable or incomplete, inform the customer and invite them to try again later.
- For general conversation and greetings, respond directly without calling the catalogue tool.

These rules help maintain reliable and consistent customer communication.

## 6. Supported Languages

The assistant is instructed to respond in the customer's language:

- French
- Arabic
- Algerian Darija

Responses should remain concise, friendly, clear, and commercially professional.

## 7. Error Handling

The catalogue tool is configured with `continueRegularOutput` error handling.

If the catalogue tool fails, returns no records, or provides incomplete data, the assistant must not fabricate an answer or expose technical errors.

Instead, it should apologize briefly, explain that product information is temporarily unavailable, and invite the customer to try again later.

## 8. Scope and Limitations

The assistant currently provides:

- Automated customer support.
- Product information retrieval.
- Product comparisons.
- Product recommendations.
- Availability and price inquiries.
- Multilingual customer communication.

**Important:** Agent 007
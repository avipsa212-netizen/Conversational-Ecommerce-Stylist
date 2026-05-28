# 🛍️ Conversational E-Commerce Personal Stylist

An interactive, data-driven semantic search runtime that transforms static product inventories into an intelligent, personalized conversational shopping experience.

## 🛠️ System Architecture & Workflow
1. **Database Parsing:** Ingests the current store catalog, pricing matrices, and style descriptors directly from `inventory.csv`.
2. **Interactive Event Loop:** Runs a persistent command-line loop allowing real-time, unstructured natural language styling requests from users.
3. **Semantic Matching Engine:** Utilizes `gemini-2.5-flash` to bridge the gap between abstract human "style aesthetics" (e.g., *Pinterest style*, *gorpcore*, *minimalist*) and the catalog's style tags.
## ✨ Core Features
* **Live Session Runtime:** Stays actively open in the user terminal, accepting continuous queries until prompted to `exit`.
* **Intelligent Curation:** Instead of basic keyword matching, the AI acts as an expert stylist—understanding context, weather conditions, cultural motifs, and visual design aesthetics.
* **Structured Output Delivery:** Returns a clean JSON response pairing selected `product_ids` with a custom-themed collection title and the deep professional rationale behind the choices.

## 🚀 How to Run
1. Run the interactive terminal application:
   ```bash
   python main.py
2.Input any style vibe or occasion when prompted (e.g., cozy vintage aesthetic for winter layering).

3.Type exit to close the session loop.
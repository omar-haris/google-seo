# Recipe

Source: Google Search Central (developers.google.com/search, /crawling, Search Console Help, Search Central Blog), read page by page, Nov 2026.

## Recipe
- Enhancements: recipe rich result, host carousel (ItemList), guided recipes (Assistant). Only for preparing a dish (not "facial scrub", "party ideas"). Carousel needs ItemList + summary page listing all recipes.
- Required: image (crawlable; multiple high-res ≥50K px; 16x9, 4x3, 1x1), name.
- Recommended: aggregateRating (single review → valid reviewer name), author, cookTime (with prepTime), datePublished, description, keywords (season/holiday/descriptors, comma-separated; not category/cuisine), nutrition.calories (requires recipeYield servings), prepTime, recipeCategory, recipeCuisine, recipeIngredient (only necessary text), recipeInstructions (HowToStep recommended; HowToSection for multi-section; text acceptable; no "Step 1", "Directions", no metadata), recipeYield (number of servings; or "6 cookies"), totalTime (or cookTime+prepTime), video.
- HowToSection: itemListElement HowToStep, name. HowToStep: itemListElement (HowToDirection/HowToTip text) or text; image (.jpg/.png/.gif); name (short summary, not "Step 1"); url (anchor); video (VideoObject/Clip).
- ItemList: itemListElement ListItem position, url (unique).

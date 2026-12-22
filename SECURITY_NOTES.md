# Security baseline

- 2026-12-22: Anonymous GET to `/recipes` returned all recipes, including ones with `is_public: false`. 
  - Requester: not authenticated
  - Method: GET
  - Path: /recipes
  - Outcome: 200 OK, full list of recipes
  - Security impact: any anonymous caller can read private recipes if they know this URL.


  - 2026-12-22: Anonymous POST to `/recipes` created a new recipe.
  - Requester: not authenticated
  - Method: POST
  - Path: /recipes
  - Outcome: 201 CREATED, new recipe persisted
  - Security impact: any anonymous caller can add data to the recipes collection.


  - 2026-12-22: Anonymous DELETE to `/recipes/4` deleted an existing recipe.
  - Requester: not authenticated
  - Method: DELETE
  - Path: /recipes/4
  - Outcome: 204 NO CONTENT, recipe removed from list
  - Security impact: any anonymous caller who knows an item URL can delete recipes.

  - 2026-12-22: Anonymous GET to `/recipes/3` returned the secret recipe with `is_public: false`.
  - Requester: not authenticated
  - Method: GET
  - Path: /recipes/3
  - Outcome: 200 OK, recipe details including non-public data
  - Security impact: any anonymous caller who guesses or discovers the URL can read this private recipe; hiding it from a UI does not protect it.

  
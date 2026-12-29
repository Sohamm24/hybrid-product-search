schema = {
    "name": "products",
    "fields": [
        
        # Searchable text fields
        {
            "name": "name",
            "type": "string",
        },

        {
            "name": "category",
            "type": "string",
            "facet": True, # facetable for filtering and faceting in search results
        },

        {
            "name": "sub_category",
            "type": "string",
            "facet": True,
        },

        # Filterable and facetable IDs
        {
            "name": "category_id",
            "type": "int32",
            "facet": True,
        },

        {
            "name": "sub_category_id",
            "type": "int32",
            "facet": True,
        },

        # Filterable and sortable numerics
        {
            "name": "price",
            "type": "float",
            "facet": True,
        },

        {
            "name": "ratings",
            "type": "float",
            "facet": True,
            "optional": True,
        },

        {
            "name": "review",
            "type": "int32",  # coerce None -> 0 on index
        },

        # Display-only fields (stored on disk, not indexed in RAM)
        {
            "name": "image",
            "type": "string",
            "index": False,
            "optional": True,
        },

        {
            "name": "original_price",
            "type": "float",
            "index": False,
            "optional": True,
        },

        {
            "name": "quantity",
            "type": "string",
            "index": False,
            "optional": True,
        },

        {
          "name": "popularity_score", 
          "type": "float",
        },

        # Hybrid search auto-embedding
        {
            "name": "embedding",
            "type": "float[]",
            "embed": {
                "from": [
                    "name",
                    "category",
                    "sub_category",
                ],
                "model_config": {
                    "model_name": "ts/all-MiniLM-L12-v2",
                },
            },
        },
    ],
    "default_sorting_field": "popularity_score", 
}

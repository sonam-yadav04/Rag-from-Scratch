# def reciprocal_rank_fusion(
#     result_lists: list[list[dict]],
#     k: int = 60
# ) -> list[dict]:
#     if k <= 0:
#       raise ValueError("k must be positive")

#     fused_scores = {}
#     chunk_lookup = {}
#     for results in result_lists:

#         for rank, chunk in enumerate(results, start=1):

#             chunk_id = chunk["id"]

#             if chunk_id not in fused_scores:
#                 fused_scores[chunk_id] = 0.0
#                 chunk_lookup[chunk_id] = chunk

#             fused_scores[chunk_id] += 1 / (k + rank)

#     ranked_chunks = []

#     for chunk_id, score in fused_scores.items():

#         ranked_chunks.append({
#             **chunk_lookup[chunk_id],
#             "rrf_score": score
#         })

#     ranked_chunks.sort(
#         key=lambda item: item["rrf_score"],
#         reverse=True
#     )


#     return ranked_chunks

def reciprocal_rank_fusion(
    result_lists: list[list[dict]],
    k: int = 60
) -> list[dict]:
    if k <= 0:
      raise ValueError("k must be positive")

    fused_scores = {}
    chunk_lookup = {}
    for results in result_lists:

        for rank, chunk in enumerate(results, start=1):

            chunk_id = chunk["id"]

            if chunk_id not in fused_scores:
                fused_scores[chunk_id] = 0.0
                chunk_lookup[chunk_id] = chunk

            fused_scores[chunk_id] += 1 / (k + rank)

    ranked_chunks = []

    for chunk_id, score in fused_scores.items():

        ranked_chunks.append({
            **chunk_lookup[chunk_id],
            "rrf_score": score
        })

    ranked_chunks.sort(
        key=lambda item: item["rrf_score"],
        reverse=True
    )

    return ranked_chunks

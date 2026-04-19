from wardrobe.utils.async_utils import run_parallel

def parallel_score(cloths, scorer, input_metadata):

    tasks = []
    for cloth in cloths:
        tasks.append((scorer, (cloth.metadata or {}, input_metadata)))

    results = run_parallel(tasks)

    scored = []
    for i, score in enumerate(results):
        if score > 0:
            scored.append({
                "cloth_id": cloths[i].id,
                "score": score
            })

    return scored
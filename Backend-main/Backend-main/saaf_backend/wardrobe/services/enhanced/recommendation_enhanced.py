from wardrobe.services.recommendation_service import RecommendationService
from wardrobe.utils.service_decorators import cache_response, invalidate_cache
from wardrobe.utils.advanced_concurrency import redis_lock, atomic_with_lock
from wardrobe.utils.parallel_recommendation_helper import parallel_score

# =========================
# 🔑 KEYS
# =========================
def recommendation_key(user_id, base_outfit_id):
    return f"recommendation:{user_id}:{base_outfit_id}"

def recommendation_lock(user_id, base_outfit_id):
    return f"rec_lock:{user_id}:{base_outfit_id}"


class SuperRecommendationService:

    @staticmethod
    @redis_lock(lambda user_id, base_outfit_id, input_metadata: recommendation_lock(user_id, base_outfit_id))
    @atomic_with_lock
    @invalidate_cache(lambda user_id, base_outfit_id, input_metadata: recommendation_key(user_id, base_outfit_id))
    def generate_recommendation(user_id, base_outfit_id, input_metadata):

        # 🔥 STEP 1: fetch clothes
        cloths = RecommendationService.cloth_repo.find_by_sso_id(user_id)
        if not cloths:
            raise Exception("No clothes found")

        # 🔥 STEP 2: parallel scoring
        scored_items = parallel_score(
            cloths,
            RecommendationService._calculate_score,
            input_metadata
        )

        # 🔥 STEP 3: sorting
        scored_items.sort(key=lambda x: x["score"], reverse=True)

        recommended = [item["cloth_id"] for item in scored_items[:5]]
        confidence = RecommendationService._calculate_confidence(scored_items)

        # 🔥 STEP 4: save using repo (no modification)
        result = RecommendationService.repo.save_recommendation({
            "user_id": user_id,
            "base_outfit_id": base_outfit_id,
            "recommended_items": recommended,
            "confidence_score": confidence
        })

        return result


    # =========================
    # ⚡ GET (CACHED)
    # =========================
    @staticmethod
    @cache_response(lambda user_id: f"user_recommendations:{user_id}", ttl=600)
    def get_recommendations(user_id):
        return RecommendationService.get_recommendations(user_id)
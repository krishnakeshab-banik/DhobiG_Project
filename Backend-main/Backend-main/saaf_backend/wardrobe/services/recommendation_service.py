from wardrobe.utils.color_utils import COLOR_GROUPS, COMPLEMENTARY
from wardrobe.factories.repository_factory import RepositoryFactory
from wardrobe.observers.event_instance import event_manager

# 🔐 SECURITY IMPORTS
from wardrobe.security.guards import (
    validate_authenticated,
    validate_required_fields,
    validate_string_length,
    ValidationException
)

class RecommendationService:
    repo = RepositoryFactory.get_recommendation_repository()
    cloth_repo = RepositoryFactory.get_cloth_repository()

    @staticmethod
    def generate_recommendation(user_id, base_outfit_id, input_metadata):

        # 🔐 SECURITY START
        validate_authenticated(user_id)

        validate_required_fields(
            {
                "user_id": user_id,
                "base_outfit_id": base_outfit_id,
                "input_metadata": input_metadata
            },
            ["user_id", "base_outfit_id", "input_metadata"]
        )

        if not isinstance(input_metadata, dict):
            raise ValidationException("input_metadata must be a dictionary")

        if len(input_metadata) > 50:
            raise ValidationException("Too many metadata fields")

        # validate string fields inside metadata
        for key, value in input_metadata.items():
            if isinstance(value, str):
                validate_string_length(value, key, max_length=100)
        # 🔐 SECURITY END

        user_cloths = RecommendationService.cloth_repo.find_by_sso_id(user_id)
        if not user_cloths:
            raise Exception("No clothes found")
        
        scored_items = []
        for cloth in user_cloths:
            metadata = cloth.metadata or {}
            score = RecommendationService._calculate_score(metadata, input_metadata)
            if score > 0:
                scored_items.append({
                    "cloth_id": cloth.id,
                    "score" : score
                })

        scored_items.sort(key = lambda x: x["score"], reverse=True)
        recommended = [item["cloth_id"] for item in scored_items[:5]]
        confidence = RecommendationService._calculate_confidence(scored_items)

        result = RecommendationService.repo.save_recommendation({
            "user_id" : user_id,
            "base_outfit_id": base_outfit_id,
            "recommended_items" : recommended,
            "confidence_score" : confidence
        })

        event_manager.notify({
            "event_type": "RECOMMENDATION_GENERATED",
            "user_id": str(user_id),
            "data": {
                "base_outfit_id": base_outfit_id,
                "recommended_count": len(recommended),
                "confidence_score": confidence,
                "top_score": scored_items[0]["score"] if scored_items else 0
            }
        })

        return result

    @staticmethod
    def get_recommendations(user_id):

        # 🔐 SECURITY START
        validate_authenticated(user_id)
        # 🔐 SECURITY END

        return RecommendationService.repo.get_user_recommendations(user_id)
    

    ## PRIVATE METHODS (UNCHANGED)

    @staticmethod
    def get_all_colors(meta):
        colors = []
        if meta.get("primary_color"):
            colors.append(meta["primary_color"].lower())
        if meta.get("secondary_colors"):
            colors.extend([c.lower() for c in meta["secondary_colors"]])
        return colors

    @staticmethod
    def color_score(meta1, meta2):

        colors1 = RecommendationService.get_all_colors(meta1)
        colors2 = RecommendationService.get_all_colors(meta2)

        if not colors1 or not colors2:
            return 0

        score = 0

        for c1 in colors1:
            for c2 in colors2:
                if c1 == c2:
                    score += 3
                elif c1 in COLOR_GROUPS and c2 in COLOR_GROUPS[c1]:
                    score += 2
                elif c2 in COLOR_GROUPS and c1 in COLOR_GROUPS[c2]:
                    score += 2
                elif c1 in COMPLEMENTARY and c2 in COMPLEMENTARY[c1]:
                    score += 2

        return min(score, 5)

    @staticmethod
    def _calculate_score(meta, input_meta):
        score = 0
        if meta.get("clothing_type") == input_meta.get("clothing_type"):
            return 0

        score += RecommendationService.color_score(meta, input_meta)

        if meta.get("fit_type") == input_meta.get("fit_type"):
            score += 1

        if meta.get("pattern") == input_meta.get("pattern"):
            score += 1

        if meta.get("texture") == input_meta.get("texture"):
            score += 1

        if meta.get("fabric_composition") == input_meta.get("fabric_composition"):
            score += 1

        return score
    
    @staticmethod
    def _calculate_confidence(scored_items):
        if not scored_items:
            return 0.0
        max_score = scored_items[0]["score"]
        return min(max_score / 10, 0.95)
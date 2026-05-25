import random
from typing import List
from pydantic import BaseModel

class SyntheticProfile(BaseModel):
    source_url: str
    estimated_experience_years: int
    core_stack_match: List[str]
    raw_resume_text: str

class PeopleAnalyticsDataGenerator:
    """Generador de talento sintético para simulaciones de People Analytics sin sesgos."""
    def __init__(self, seed: int = 42):
        random.seed(seed)
        # Basado en estructuras reales de equipos de alta tecnología
        self.tech_clusters = {
            "architecture_squad": ["Rust", "Go", "Kafka", "gRPC", "ZeroMQ", "Kubernetes"],
            "data_engineering": ["Python", "Spark", "Flink", "Snowflake", "ClickHouse"],
            "fintech_backend": ["Java", "Spring Boot", "AWS", "PostgreSQL", "Docker"]
        }
        self.methodologies = ["Domain-Driven Design (DDD)", "Event Sourcing", "CQRS", "Agile/Scrum"]

    def _generate_single_profile(self, cluster_name: str, idx: int) -> SyntheticProfile:
        stack = self.tech_clusters.get(cluster_name, ["Python"])
        selected_stack = random.sample(stack, k=random.randint(3, 4))
        methods = random.sample(self.methodologies, k=random.randint(1, 2))
        experience = random.randint(3, 15)
        
        raw_resume = (
            f"Professional Profile:\n"
            f"- Technical specialist with {experience} years of experience in distributed infrastructure.\n"
            f"- Hands-on expertise: {', '.join(selected_stack)}.\n"
            f"- Frameworks & Methodologies: {', '.join(methods)}."
        )
        return SyntheticProfile(
            source_url=f"https://github.com/synthetic-profile-id-{idx:03d}",
            estimated_experience_years=experience,
            core_stack_match=selected_stack,
            raw_resume_text=raw_resume
        )

    def generate_candidate_pool(self, size_per_cluster: int = 2) -> List[SyntheticProfile]:
        pool = []
        idx = 1
        for cluster in self.tech_clusters.keys():
            for _ in range(size_per_cluster):
                pool.append(self._generate_single_profile(cluster, idx))
                idx += 1
        return pool

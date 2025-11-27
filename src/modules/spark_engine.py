from pyspark.sql import SparkSession
from pyspark.ml.feature import VectorAssembler
from pyspark.ml.recommendation import ALS

def spark_recommend_movies(ratings_csv, movies_csv, user_id):
    spark = SparkSession.builder \
        .appName("MovieDudeSparkEngine") \
        .getOrCreate()

    # Load data
    ratings = spark.read.csv(ratings_csv, header=True, inferSchema=True)
    movies = spark.read.csv(movies_csv, header=True, inferSchema=True)

    # Prepare ALS model
    als = ALS(
        maxIter=10,
        regParam=0.1,
        userCol="userId",
        itemCol="movieId",
        ratingCol="rating",
        coldStartStrategy="drop"
    )

    model = als.fit(ratings)

    # Get recommendations
    user_recommendations = model.recommendForAllUsers(10)

    result = (
        user_recommendations
        .filter(f"userId == {user_id}")
        .select("recommendations")
        .collect()
    )

    if not result:
        print("No recommendations found for this user.")
        return

    movie_ids = [r.movieId for r in result[0].recommendations]

    final = movies.filter(movies.movieId.isin(movie_ids))
    final.show(truncate=False)

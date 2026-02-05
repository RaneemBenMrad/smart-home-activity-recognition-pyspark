# Smart Home Activity Recognition with PySpark

**Big Data 2 Mini-Project**  
Analysis, preparation and exploitation of the "Multi-sensor Smart Home Activity" dataset using PySpark and Spark ML.

## Project Context
This project consists in building a complete distributed data processing pipeline to recognize daily human activities (Sleeping, Eating, Toileting, Showering, etc.) from multi-sensor IoT data collected in a smart home environment.

The goal is to:
- Explore the dataset potential
- Understand sensor behavior and temporal patterns
- Propose and implement a meaningful machine learning task using Spark ML

## Dataset
- **Source**: [Multi-sensor dataset of human activities in a smart home environment](https://data.mendeley.com/datasets/t9n68ykfk3/1)
- **Volume**: ≈ 2.5 million events
- **Sensors**: PIR motion, contact, magnetic, light, temperature-humidity, pressure, smart plugs, etc.
- **Annotated activities**: 9 main classes (Sleeping, Eating, Toileting, Showering, Grooming, Dressing, Watching TV, etc.)
- **Temporal coverage**: Continuous measurements over several days

See the original layout of sensors in the experimental house:

![Sensor layout in the smart home](https://i.imgur.com/placeholder-smart-home-layout.png)  
*(Figure 1 – Distribution of sensors in the experimental smart home environment)*

## Technologies Used
- **PySpark** — distributed data loading, cleaning, temporal feature engineering (sliding windows)
- **Spark ML** — multi-class classification (Random Forest, Gradient Boosted Trees, etc.)
- (Optional) **Kafka + Spark Structured Streaming** — real-time activity detection pipeline


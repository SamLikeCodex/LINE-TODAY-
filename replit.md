# Movie Data Analytics Platform

## Overview

This project is a movie data analytics platform that processes and analyzes movie ranking information from various sources. The system focuses on collecting, processing, and analyzing movie popularity data, ratings, and genre classifications. It appears to be designed for tracking movie performance and trends in what seems to be a Taiwanese or Chinese market context, given the presence of traditional Chinese movie titles and local films like "角頭－鬥陣欸" (Gatao series).

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Data Processing Layer
The core architecture is built around a centralized `DataProcessor` class that handles multiple data sources:

- **Modular Data Loading**: Separate methods for different data sources (movie rankings, Demon Slayer data, Gatao data)
- **Pandas-based Processing**: Leverages pandas DataFrames for efficient data manipulation and analysis
- **NumPy Integration**: Uses NumPy for numerical computations and array operations

### Data Structure Design
The system uses structured dictionaries to organize movie data:

- **Ranking System**: Tracks movies by rank (1-20 scale)
- **Multi-language Support**: Handles both English and traditional Chinese movie titles
- **Genre Classification**: Implements comma-separated genre tagging for flexible categorization
- **Rating System**: Uses decimal-based rating scale (likely 0-10)

### Data Sources
The architecture supports multiple specialized datasets:

- **Movie Rankings Data**: General popularity rankings with comprehensive metadata
- **Demon Slayer Data**: Specialized dataset for anime franchise analysis
- **Gatao Data**: Dedicated tracking for specific film series

### Design Patterns
- **Singleton-like Initialization**: Single DataProcessor instance manages all data sources
- **Lazy Loading**: Data is loaded once during initialization and cached in memory
- **Separation of Concerns**: Each data source has its own loading method

## External Dependencies

### Core Libraries
- **Pandas**: Primary data manipulation and analysis library
- **NumPy**: Numerical computing and array operations

### Data Sources
The system appears to integrate with external movie databases or APIs to collect:
- Movie ranking information
- Rating data
- Genre classifications
- Multi-language movie titles

### Potential Integrations
Based on the data structure, the system likely interfaces with:
- Movie databases (IMDb, TMDb, or local equivalents)
- Box office tracking services
- Social media sentiment analysis platforms
- Streaming platform APIs

The architecture is designed to be extensible, allowing for additional data sources and processing methods to be added as the platform grows.
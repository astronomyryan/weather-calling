# Postgres/PostGIS Migration Guide

This guide describes how to move from SQLite to Postgres/PostGIS for spatial queries.

## Steps

1. Update `DATABASE_URL` to a Postgres DSN, for example:

   postgres://user:password@localhost:5432/weather

2. Enable PostGIS in your database:

   CREATE EXTENSION IF NOT EXISTS postgis;

3. Install `geoalchemy2` and update your models to use a geometry column.

## Example Model

```python
from geoalchemy2 import Geometry
from sqlalchemy import Column, Integer

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    geom = Column(Geometry("POINT", srid=4326))
```

## Example Spatial Query

```python
from geoalchemy2.shape import from_shape
from shapely.geometry import Point

point = from_shape(Point(lon, lat), srid=4326)
users = (
    db.query(User)
    .filter(User.geom.ST_Contains(alert_polygon))
    .all()
)
```

# levels model
## features:
- [x] each level has its own drawBackground() method
- [x] level's state data can be written to json and created from json
- [x] universe class that knows the order levels should be in (wraps a list)

note: levels were later renamed to screens and the universe class renamed to the level class for clarity

## planning for level json setup
```python
Level { # NOTE: later renamed to 'screen'
    backgroundImage : path/to/background_image.jpg,
    foregroundImage : path/to/foreground_image.jpg,
    foregroundCollisionMapCalls = {
            {
                "type" = Rect,
                pointSets = [
                    {(200,100,200),(200,100,200),(200,100,200),(200,100,200)},
                    {(220,100,200),(200,100,200),(200,100,200),(200,100,200)},
                    {(80, 100,200),(200,100,200),(200,100,200),(200,100,200)},
                    {(600,100,200),(200,100,200),(200,100,200),(200,100,200)}
                ],
    }
}
```
## review
a lot of the initial ideas here were dropped, modified or replaced.
I decided that the pirsuit of a single screen class without children for each individual screen was unhelpful so I dropped the idea of storing a collision data map
I didn't impliment it but I think the idea of making a different foregroundCollisionObject class would be worth investigating
I think most of this code could be useful in a game that has to store data for each screen (puzzle states, secret unlocks, enemy kills etc.)


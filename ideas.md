# levels model
## features:
- [ ] each level has its own drawBackground() and spawnEnemies() methods
- [ ] each level has its own modifiers
- [ ] levels can be completely written to json and created from json (background images, foreground images)
- [ ] universe class that knows the order levels should be in (wraps a list)


## planning for level json setup
```python
Level {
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

# IPv4 failover banner and project cards

This AI-assisted artwork illustrates [Jils Roy’s offline routing lab](https://github.com/Host455/it-infrastructure-labs/tree/main/ipv4-route-selection). The loop follows the fictional destination `198.51.100.200`. The two /25 routes use edge A at metric 100 and edge B at metric 200. When A becomes unavailable, B takes over for that destination. The animation resets for replay.

The model illustrates the route selection. It does not measure real packet delivery, timing or reachability. The four small card animations are illustrations for the linked projects. The profile supplies a still image for each animation when the viewer prefers reduced motion.

## Rebuild locally

Use a clean working copy. The scripts regenerate the media files in this directory. The artwork uses Blender 4.3 with Cycles, Python 3, Pillow and NumPy. Supply the following open font files under a local directory called `fonts`, or substitute the path to an equivalent directory in all three commands.

- `space-grotesk/SpaceGrotesk_700Bold.ttf`
- `space-grotesk/SpaceGrotesk_400Regular.ttf`
- `dm-mono/DMMono_400Regular.ttf`

Run from this directory after installing Pillow and NumPy in your Python environment.

```bash
blender -b --factory-startup --python-exit-code 1 --python studio.py -- ./fonts 175 primary backup
python3 motion.py ./fonts
python3 cards.py ./fonts
```

Blender generates two high-resolution scenes and the projected path coordinates. The motion renderer places light pulses along those paths and reuses a common colour palette for the GIF. The card renderer draws independent project icons. Keep the font files, large scene renders and intermediate coordinates local.

[Previous profile artwork and dated activity graphics](../portfolio/README.md)

# Host455 profile artwork

The illustration, service paths, terminal, project cards and skill badges are original, AI-assisted graphics for Jils Roy's GitHub profile. Images are stored in this repository and the animation has static equivalents. The earlier artwork and source are available in the [first profile design](../README.md).

## Public GitHub activity

`activity-snapshot.json` is a dated record of Host455's public contribution calendar. The renderer confirms the account, verifies the bounds and checks that the daily counts add up to GitHub's total. Streaks count consecutive nonzero days in the captured UTC calendar. The streak at capture ends on the last displayed date. Each column represents one week and each row represents a day of the week, starting on Sunday. The terrain height reflects the observed count for each day, and the animated snake travels over those same fixed tiles. See the [source calendar](https://github.com/Host455#js-contribution-activity-description) for live activity.

The renderer runs offline on local files. A verified snapshot can be refreshed by replacing the JSON with a new public-only calendar, regenerating the activity images and updating the date and values in the profile README. [GitHub documentation on contribution calendars](https://docs.github.com/en/account-and-profile/concepts/contributions-on-your-profile).

## Reproduce

Run from this directory with Python 3.10+, Pillow and DejaVu Sans and Sans Mono fonts available to Pillow.

```bash
python3 -m pip install Pillow
python3 render.py
```

Use `python3 render.py --only-activity` to regenerate the calendar images after updating the snapshot.

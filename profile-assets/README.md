# Profile visuals — Operations Terminal

Original AI-assisted graphics created for Jils Roy's public Host455 profile. These are self-contained repository assets (no image-proxy service, analytics tracker, credential, or GitHub Actions write permission is needed).

- `banner.gif`: animated vector-style network and server illustration with identity/title.
- `typing.gif`: cycling terminal introduction.
- `divider.gif`: subtle moving signal divider.
- `skills.png`: technology badges for training and lab skills.
- `project-*.png`: clickable project-card art; reported validation counts refer to the linked repository documentation on 5–6 December 2026.
- `stats.png`, `snake.gif`, `contributions-3d.png`: date-stamped renderings of the public GitHub contribution calendar. The snake is a decorative animation of the same data.

## Recorded activity

The public contributions setting was inspected in the GitHub profile UI and private contributions were off. Seven public repositories were independently confirmed from public repository search. The displayed calendar covered 7 December 2025 to 6 December 2026 and showed 57 contributions. The associated counts are recorded in `activity-snapshot.json` and sum to 57; they were captured before this profile update, not fabricated or projected. GitHub calendar days are UTC. A streak here is consecutive nonzero dates in the captured calendar, ending on its most recent date; not an all-time statistic.

The profile renders a dated snapshot, not a live counter. Use [the GitHub profile](https://github.com/Host455) to see current activity. Private activity and undisclosed repository data are not included.

## Reproduce

Install Python 3.10+ with Pillow and the DejaVu Sans and DejaVu Sans Mono fonts. From this directory run:

```bash
python render_profile.py
```

Only local inputs are read. The script validates the account, dates, counts and public-only flag, computes streaks, draws the graphics, and reports image dimensions and frame counts. To refresh the activity graphics, replace the snapshot with a new verified public-only calendar and its matching date range and repository/total counts; regenerate only after confirming that private contributions remain excluded. Update dated prose and card-validation claims in the profile only when the underlying evidence changes. Do not create artificial contributions to inflate these visuals.

GitHub documentation: [Contributions on your profile](https://docs.github.com/en/account-and-profile/concepts/contributions-on-your-profile).

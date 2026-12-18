# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Keyboard and Mouse Feature Extraction Implementation

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Let T denote window length in seconds and N the number of selected presses. Press rate is N/T in events per second. Given chronological press times tᵢ, inter-press intervals are tᵢ₊₁ − tᵢ in seconds. Both implementations count intervals greater than two seconds as pauses. For a finite series x with n observations, the mean is Σxᵢ/n, the population standard deviation is √(Σ(xᵢ − mean)²/n), and the median is the middle order statistic or the mean of the middle two. Empty finite series yield missing moments.

keyboard_features pairs holds by tab and key inside the window. A repeat down contributes to press counts but keeps the first pending press for that hold. Release-to-press differences reference the latest release in the same tab, which may be reused. The primary release contains no keyups, so hold and release-to-press moments are unavailable. Press intervals themselves can cross tab boundaries. In build_secondary the input row pairs press and release already. A hold is release minus press and counts only when nonnegative with release before the rating. The next valid pair's press minus the prior valid pair's release can be negative when the keys overlap.

In mouse_features, adjacent screen positions (xᵢ,yᵢ) yield dᵢ = √((xᵢ − xᵢ₋₁)² + (yᵢ − yᵢ₋₁)²). A usable segment has finite distance, the same tab and a positive time difference Δtᵢ of at most two seconds. Speed vᵢ = dᵢ/Δtᵢ is measured in pixels per second. Signed acceleration aᵢ = (vᵢ − vᵢ₋₁)/Δtᵢ requires two consecutive usable segments and has units of pixels per second squared. Distance sums usable segments. All event rows enter the event rate, whereas only explicit left and right click events enter the click rate. Event gaps include window boundaries. The inactivity proxy sums max(gap − 2, 0) seconds and the pause count counts gaps above two seconds.

Kaggle speed moments, count and count divided by T use nonnegative samples. Source speed units are undocumented. Its selected input supplies no coordinate-derived path, acceleration or click frequency. The standalone feature matrix distinguishes missing measurements, source-specific features and observed zero counts. Equal or reversed mouse times cannot yield infinite speed. Event count thresholds are eligibility screens, so an eligible row can still carry missing individual summaries.

TABLE II. Predictor definitions by source
| Feature | Figshare implementation | Kaggle implementation | Unit |
| --- | --- | --- | --- |
| kb_press_count | Window keydown count | Window press-row count | count |
| kb_press_hz | Press count / T | Press count / T | events/s |
| kb_pause_count | Count of inter-press gaps > 2 s | Same rule | count |
| kb_release_count | Count of release events (zero observed) | Number of valid pairs | count |
| kb_pair_count | Matched holds (zero observed) | Valid holds | count |
| kb_hold_seconds_{mean,std,median} | Paired hold duration; unavailable | Release minus press, valid pairs only (mean, population standard deviation and median) | seconds |
| kb_interkey_seconds_{mean,std,median} | Successive press-time differences (mean, population standard deviation and median) | Successive press-time differences (mean, population standard deviation and median) | seconds |
| kb_release_to_press_seconds_{mean,std,median} | Press minus last release in tab; unavailable | Press minus preceding valid pair release (mean, population standard deviation and median) | seconds |
| mouse_move_count | Count of Mouse Move events | Unavailable | count |
| mouse_event_hz | All mouse events / T | Unavailable | events/s |
| mouse_distance_pixels | Sum of valid segment lengths | Unavailable | pixels |
| mouse_click_hz | Explicit Left Click and Right Click count / T | Unavailable | events/s |
| mouse_idle_seconds | Sum of max(gap − 2 s, 0) | Unavailable | seconds |
| mouse_pause_count | Number of event gaps > 2 s | Unavailable | count |
| mouse_speed_pixels_s_{mean,std,median} | Valid segment speeds, pixels/s (mean, population standard deviation and median) | Unavailable | pixels/s |
| mouse_acceleration_pixels_s2_{mean,std,median} | Successive valid speed differences / current Δt, pixels/s² (mean, population standard deviation and median) | Unavailable | pixels/s² |
| mouse_sample_count | Unavailable | Nonnegative speed sample count | count |
| mouse_sample_hz | Unavailable | Valid speed samples / T | events/s |
| mouse_speed_source_units_{mean,std,median} | Unavailable | Nonnegative speeds, source units (mean, population standard deviation and median) | source units |
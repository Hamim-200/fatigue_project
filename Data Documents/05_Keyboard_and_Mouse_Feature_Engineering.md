# Privacy-Preserving Detection of Cognitive Fatigue from Keystroke and Mouse Dynamics

## Keyboard and Mouse Feature Engineering

Most. Tasnima Nasrin (2131454642) · A.B.M Fuad Ahmed Nur (2132742042) · Kazi Hamim Ahmed (2121665042)

Department of Electrical and Computer Engineering, North South University · CSE498R · Fall 2026

Feature construction retains numerical summaries for a single observation interval of duration T seconds. For N press events, the press rate is R = N/T. In chronological order, IKIᵢ = tᵢ₊₁ − tᵢ. For n finite intervals, the mean is Σ IKIᵢ/n. Each family of moments below includes the arithmetic mean, population standard deviation (divisor n) and median. No finite values produce missing moments. A single finite observation has standard deviation zero.

In Figshare [25], inter-press differences span successive presses in the sorted window without a same-tab restriction. For holds, the pending key is indexed by tab and key code. Repeated downs count as presses but leave the first pending time unchanged. A matching release closes that hold. Every release updates the tab's last-release time, even without a match. Subsequent downs in that tab can reuse that release reference until another release occurs. This is not a one-to-one flight-time pairing. No releases occur in the acquired data. In Kaggle [26], each source row already pairs a press with a release. The next eligible pair's press minus the previous eligible pair's release may be negative when keys overlap.

For adjacent Figshare moves, dᵢ = √((Δxᵢ)² + (Δyᵢ)²) in screen pixels. A segment is valid only for the same tab, finite distance and 0 < Δtᵢ ≤ 2 seconds. Then vᵢ = dᵢ/Δtᵢ. For two consecutive valid segments, aᵢ = (vᵢ − vᵢ₋₁)/Δtᵢ. This is signed change in scalar speed. Event gaps include both window boundaries and all mouse event types. The inactivity proxy sums only the excess over two seconds in each gap. It measures silence in the recording, which can also occur during reading or device switching.

TABLE II. Implemented predictor families (M denotes mean, population SD and median)
|Feature or prefix|Figshare|Kaggle|
|---|---|---|
|kb_press_count|Window keydown count|Window press-row count|
|kb_press_hz|Press count / T|Press count / T|
|kb_pause_count|Count of inter-press gaps > 2 s|Same rule|
|kb_release_count|Count of release events (zero observed)|Number of valid pairs|
|kb_pair_count|Matched holds (zero observed)|Valid holds|
|kb_hold_seconds (M)|Paired hold duration; unavailable|Release minus press, valid pairs only|
|kb_interkey_seconds (M)|Successive press-time differences|Successive press-time differences|
|kb_release_to_press_seconds (M)|Press minus last release in tab; unavailable|Press minus preceding valid pair release|
|mouse_move_count|Count of Mouse Move events|Unavailable|
|mouse_event_hz|All mouse events / T|Unavailable|
|mouse_distance_pixels|Sum of valid segment lengths|Unavailable|
|mouse_click_hz|Explicit Left Click and Right Click count / T|Unavailable|
|mouse_idle_seconds|Sum of max(gap − 2 s, 0)|Unavailable|
|mouse_pause_count|Number of event gaps > 2 s|Unavailable|
|mouse_speed_pixels_s (M)|Valid segment speeds, pixels/s|Unavailable|
|mouse_acceleration_pixels_s2 (M)|Successive valid speed differences / current Δt, pixels/s²|Unavailable|
|mouse_sample_count|Unavailable|Nonnegative speed sample count|
|mouse_sample_hz|Unavailable|Valid speed samples / T|
|mouse_speed_source_units (M)|Unavailable|Nonnegative speeds, source units|

Kaggle provides speed samples in undocumented source units. No verified secondary distance, acceleration, clicks or coordinate-based path can be derived from the selected files. Conversely, the primary release permits geometric summaries but does not support hold or release-to-press measurements. A zero count of releases records what was observed; it does not imply zero dwell time.

## References

[25] R. Varandas, I. Silveira, and H. Gamboa, “Cognitive Fatigue,” *Figshare, dataset, version 3*, 2025. https://doi.org/10.6084/m9.figshare.28188143.v3

[26] chaminduweerasinghe, “Stress Detection by Keystroke,App & Mouse Changes,” *Kaggle, dataset, version 1*, n.d. https://www.kaggle.com/datasets/chaminduweerasinghe/stress-detection-by-keystrokeapp-mouse-changes
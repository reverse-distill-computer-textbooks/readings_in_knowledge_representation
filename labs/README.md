# Run the labs

```sh
python3 examples/python/defaults.py --test
rustc --edition=2021 -D warnings --test examples/rust/defaults.rs -o /tmp/rkr-defaults-test
/tmp/rkr-defaults-test
rustc --edition=2021 -D warnings examples/rust/defaults.rs -o /tmp/rkr-defaults
python3 examples/python/defaults.py
/tmp/rkr-defaults
python3 examples/python/frames.py --test
rustc --edition=2021 -D warnings --test examples/rust/frames.rs -o /tmp/rkr-frames-test
/tmp/rkr-frames-test
rustc --edition=2021 -D warnings examples/rust/frames.rs -o /tmp/rkr-frames
python3 examples/python/frames.py
/tmp/rkr-frames
```

Read both source versions before changing decisions about specificity, ties, or conflicting effects. Then rerun the exhaustive small-domain checks.

## How to use

```toml
# skein.toml
[drivers.jenkins]
use = "skein_drivers_jenkins:JenkinsApi"
```

`base_url` and `user` are settings; the token comes from the environment: `SKEIN_DRIVERS__JENKINS__TOKEN`. Paths, raw calls and errors: [docs/jenkins.md](../docs/jenkins.md).

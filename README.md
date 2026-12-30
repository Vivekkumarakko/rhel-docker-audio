# Audio in Docker on RHEL

## Concept

Containers share the host kernel but normally cannot access host sound devices. Docker's `--device` option can grant access to selected ALSA devices without using `--privileged`. In this lab, the RHEL VM exposes an emulated Intel ICH sound card at `/dev/snd`. The container uses ALSA tools to enumerate it and send a test tone.

Direct ALSA access depends on device permissions and whether another process already owns the device. It does not automatically route every application through the desktop mixer. For desktop applications using PulseAudio, a PipeWire PulseAudio-compatible socket can be a better option.

## Prerequisites

RHEL with Docker running, an available sound device, permission to access it, and internet access for the Alpine image and packages. In VirtualBox, enable audio output for the VM.

## Step 1: Inspect the host device

```bash
ls /dev/snd
cat /proc/asound/cards
docker run --rm --device /dev/snd alpine:3.21 sh -c 'ls /dev/snd'
```

![Host and container devices](screenshots/01-audio-device.png)

## Step 2: List playback devices in the container

```bash
docker run --rm --device /dev/snd alpine:3.21 sh -c 'apk add alsa-utils && aplay -l'
```

![ALSA playback devices](screenshots/02-container-sound-card.png)

## Step 3: Play a test tone

Reduce your speaker volume first. The test plays one short 440 Hz tone.

```bash
docker run --rm --device /dev/snd alpine:3.21 sh -c 'apk add alsa-utils && speaker-test -t sine -l 1 -s 1'
```

![ALSA speaker test](screenshots/03-audio-test.png)

The test completed in the VM. Audible playback also depends on host volume and VirtualBox audio settings.

## Desktop audio alternative

For an application that supports PulseAudio, mount the logged-in user's PulseAudio-compatible socket and set `PULSE_SERVER`. On a PipeWire desktop it is often at `$XDG_RUNTIME_DIR/pulse/native`. Check the socket exists first. Run as the same user ID, with appropriate authentication and SELinux policy; the exact setup depends on the desktop.

```bash
test -S "$XDG_RUNTIME_DIR/pulse/native"
docker run --rm --user "$(id -u):$(id -g)" --env PULSE_SERVER=unix:/run/pulse/native --mount type=bind,src="$XDG_RUNTIME_DIR/pulse/native",dst=/run/pulse/native YOUR_PULSEAUDIO_APP_IMAGE
```

This alternative is illustrative, not tested in this lab. Some setups also require a PulseAudio cookie. Do not disable SELinux or expose the audio server over unauthenticated TCP to work around permissions. Prefer the smallest device or socket access needed.

## References

- [Docker device access](https://docs.docker.com/reference/cli/docker/container/run/)
- [PipeWire PulseAudio protocol](https://docs.pipewire.org/page_module_protocol_pulse.html)

## PDF

See [the illustrated walkthrough](RHEL-Docker-Audio-Walkthrough.pdf).

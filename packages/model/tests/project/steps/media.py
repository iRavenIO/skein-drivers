from typing import Any

from skein import File, Result, when


@when(
    "describe the image {image:file}",
    params={"image": "the image to describe"},
    examples=["WHEN describe the image {input.photo}"],
    drivers={"model": ["complete"]},
    outputs={"description": "required|text", "images": bool},
    dry_outputs={"description": "(dry run)", "images": True},
)
def describe(ctx: Any, image: File) -> Result:
    """Describe an image in one sentence with a model."""
    answer = ctx.drivers.model.complete(
        "Describe this image in one sentence.", images=[str(image.path)]
    )
    images = "images" in ctx.drivers.model.features
    return Result(0, outputs={"description": answer.text, "images": images})


@when(
    "transcribe {audio:file}",
    params={"audio": "the recording"},
    examples=["WHEN transcribe {input.call}"],
    drivers={"speech": ["transcribe"]},
    outputs={"text": "text", "seconds": "number|min:0"},
    dry_outputs={"text": "", "seconds": 0.0},
)
def transcribe(ctx: Any, audio: File) -> Result:
    """Transcribe a recording."""
    heard = ctx.drivers.speech.transcribe(str(audio.path), language="en")
    return Result(0, outputs={"text": heard.text, "seconds": heard.duration_s})

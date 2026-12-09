from pathlib import Path

from pytest import raises

from sourcextractor.config.measurement_images import FitsFile, MeasurementImage


class TestMeasurementImage:
    def test_fits_file_accepts_pathlib_path(self, fits_with_primary) -> None:
        path = Path(fits_with_primary)
        fits = FitsFile(path)
        assert fits.filename == str(path)

    def test_property_setters(self, fits_with_primary) -> None:
        """Test functionality of the CheckBoostProperties mixin"""

        im = MeasurementImage(fits_with_primary)
        # weight_absolute expects a bool, strictly
        with raises(TypeError, match='Expecting bool for weight_absolute, got int'):
            im.weight_absolute = 3

        # unless it's passed 1 or 0--this is allowed for backwards compat
        im.weight_absolute = 1
        assert im.weight_absolute is True
        im.weight_absolute = 0
        assert im.weight_absolute is False

        # weight_absolute expects a bool, strictly
        with raises(TypeError, match='Expecting bool for weight_absolute, got int'):
            im.weight_absolute = 3
        # image_hdu expects an int, strict
        with raises(TypeError, match='Expecting int for image_hdu, got bool'):
            im.image_hdu = False
        with raises(TypeError, match='Expecting int for image_hdu, got float'):
            im.image_hdu = 42.0
        # gain expects a float, but accepts an int
        im.gain = 42
        assert isinstance(im.gain, float)
        assert im.gain == 42.0

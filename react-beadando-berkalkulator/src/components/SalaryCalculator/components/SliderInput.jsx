import PropTypes from 'prop-types';
import { Slider, SliderTrack, SliderFilledTrack, SliderThumb } from '@chakra-ui/react';

const SliderInput = ({ onAdjustment }) => {
  const handleChange = (newValue) => {
    onAdjustment(newValue);
  };

  return (
      <Slider aria-label="slider-ex-1" onChange={handleChange} defaultValue={0} min={0} max={9999999} step={10000} border="4px solid #CBD5E0" borderRadius="md" sx={{backgroundColor : "#CBD5E0"}}>
        <SliderTrack>
          <SliderFilledTrack />
        </SliderTrack>
        <SliderThumb />
      </Slider>
  );
};

SliderInput.propTypes = {
  onAdjustment: PropTypes.func.isRequired,
};

export default SliderInput;

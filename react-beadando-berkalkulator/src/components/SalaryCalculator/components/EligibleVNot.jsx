import { Box, Text } from "@chakra-ui/react";
import PropTypes from "prop-types";

const EligibleVNot = ({ isEligible }) => {
  return (
    <Box p={1} borderRadius="md" bg={isEligible ? "green.200" : "red.200"} fontSize="xs">
      <Text color={isEligible ? "green" : "red"}>{isEligible ? "Jogosult" : "Nem jogosult"}</Text>
    </Box>
  );
};

EligibleVNot.propTypes = {
    isEligible: PropTypes.bool.isRequired,
  };

export default EligibleVNot;

import PropTypes from "prop-types";
import { useState, useEffect } from "react";
import EligibleVNot from "./EligibleVNot";
import { Box, Switch, FormControl, Input, Button, Modal, ModalOverlay, ModalContent, ModalHeader, ModalBody, ModalFooter, Text } from "@chakra-ui/react";

const MarriageStatusInput = ({ setIsMarried }) => {
  const [showDateInput, setShowDateInput] = useState(false);
  const [marriageDate, setMarriageDate] = useState("");
  const [isEligible, setIsEligible] = useState(false);

  useEffect(() => {
    setIsMarried(isEligible);
  }, [isEligible, setIsMarried]);

  const handleCheckboxChange = (e) => {
    const checked = e.target.checked;
    setShowDateInput(checked);
    if (!checked) {
      setMarriageDate("");
      setIsEligible(false);
    }
  };

  const handleDateInputChange = (e) => {
    setMarriageDate(e.target.value);
    const selectedDate = new Date(e.target.value);
    const today = new Date();
    const twoYearsAgo = new Date(today.getFullYear() - 2, today.getMonth(), today.getDate());
    setIsEligible(selectedDate >= twoYearsAgo && (selectedDate.getMonth() > today.getMonth() || today.getMonth() >= selectedDate.getMonth()+1));
  };

  const handleSubmit = () => {
    setShowDateInput(false);
  };

  const handleModifyDate = () => {
    setShowDateInput(true);
  };

  return (
    <Box mt={4}>
      <FormControl display="flex" alignItems="center">
        <Switch onChange={handleCheckboxChange} size="sm" mr={2}>Friss házas</Switch>
        {marriageDate && (
          <EligibleVNot isEligible={isEligible} />
        )}
        {marriageDate && (
          <Button size="sm" ml={2} onClick={handleModifyDate}>Dátum módosítása</Button>
        )}
      </FormControl>

      <Modal isOpen={showDateInput} onClose={() => setShowDateInput(false)}>
        <ModalOverlay />
        <ModalContent maxW="800">
          <ModalHeader>Házasságkötés dátuma</ModalHeader>
          <ModalBody>
            <Text>A kedvezmény először a házasságkötést követő hónapra vehető igénybe, és a házassági életközösség alatt legfeljebb 24 hónapon keresztül jár.</Text>
            <Input type="date" value={marriageDate} onChange={handleDateInputChange} />
            <Text color="gray.500">Példa dátum: 2000/10/25</Text>
          </ModalBody>
          <ModalFooter>
            <Button colorScheme="blue" mr={3} onClick={handleSubmit}>
              Mentés
            </Button>
            <Button onClick={() => setShowDateInput(false)}>Mégse</Button>
          </ModalFooter>
        </ModalContent>
      </Modal>
    </Box>
  );
};

MarriageStatusInput.propTypes = {
  setIsMarried: PropTypes.func.isRequired,
};

export default MarriageStatusInput;

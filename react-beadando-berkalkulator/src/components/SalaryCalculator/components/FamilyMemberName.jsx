import { FormLabel, Input } from "@chakra-ui/react";
import PropTypes from 'prop-types';



const FamilyMemberName = ({ name, handleNameInputChange }) => {
  return (
    <>
      <FormLabel>Családtag neve</FormLabel>
      <Input
        placeholder="Családtag neve"
        value={name}
        onChange={handleNameInputChange}
        sx={{
          backgroundColor: "white",
          border: "2px solid #CBD5E0",
          borderRadius: "md",
          boxShadow: "md",
        }}
      />
    </>
  );
};

FamilyMemberName.propTypes = {
    name: PropTypes.string.isRequired,
    handleNameInputChange : PropTypes.func.isRequired
  };

export default FamilyMemberName;

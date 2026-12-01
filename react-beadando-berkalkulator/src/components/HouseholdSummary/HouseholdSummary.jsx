import { Box, Heading, Table, Thead, Tbody, Tr, Th, Td } from "@chakra-ui/react";
import PropTypes from 'prop-types';

const HouseholdSummary = ({ tabs }) => {
  const totalNetSalary = tabs.reduce((total, tab) => total + tab.netto, 0);

  return (
    <Box mt={24} mb={8} flexGrow={2} bg={"rgb(227,227,230)"} borderRadius={"15px"} height={"50rem"} sx={{ display: 'flex', flexDirection: 'column', alignItems: 'center' }}>
      <Heading as="h3" size="md" mb={4} mt={36} align="center">
        Háztartás összesített jövedelme
      </Heading>
      <Box width="100%" overflowX="auto">
        <Table variant="simple" sx={{ backgroundColor: "white", align: "center" }} maxW={"30rem"} ml={16}>
          <Thead>
            <Tr fontWeight={"bold"}>
              <Th>Családtag neve</Th>
              <Th>Nettó fizetés</Th>
            </Tr>
          </Thead>
          <Tbody>
            {tabs.map((tab) => (
              <Tr key={tab.id}>
                <Td>{tab.name}</Td>
                <Td>{tab.netto} forint</Td>
              </Tr>
            ))}
            <Tr>
              <Td>Összesen</Td>
              <Td>{totalNetSalary} forint</Td>
            </Tr>
          </Tbody>
        </Table>
      </Box>
    </Box>
  );
};

HouseholdSummary.propTypes = {
  tabs: PropTypes.array.isRequired,
};

export default HouseholdSummary;

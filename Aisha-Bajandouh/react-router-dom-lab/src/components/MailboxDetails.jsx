import { useParams } from 'react-router';

function MailboxDetails(props) {
  const { mailboxId } = useParams();
  const selectedBox = props.mailboxes.find(
    (mailbox) => mailbox._id === Number(mailboxId)
  );

  
  if (!selectedBox) {
    return <h2>Mailbox Not Found!</h2>;
  }
  

  return (
    <>
    <h1>Mailbox Details</h1>

    <div className='details'>
      <p>Box Number: {selectedBox._id}</p>
      <p>Box Holder: {selectedBox.boxHolder}</p>
      <p>Size: {selectedBox.boxSize}</p>
    </div>
    
    
    
    
    
    </>
  
  
  )



}

export default MailboxDetails;